# Define the package name, environment name, and Python version
PACKAGE_NAME = ECOv003-L3T-L4T-JET
MODULE_NAME = $(subst -,_,$(PACKAGE_NAME))
ENVIRONMENT_NAME = $(PACKAGE_NAME)
DOCKER_IMAGE_NAME = $(shell echo $(PACKAGE_NAME) | tr '[:upper:]' '[:lower:]')
PYTHON_VERSION = $(if $(PYTHON),$(PYTHON),3.12)

# Allow passing extra flags via command line: make <target> ARGS="--progress=plain"
ARGS ?=
DOCKER_BUILD_FLAGS ?= --platform linux/amd64 $(ARGS)
DOCKER_RUN_FLAGS ?= --platform linux/amd64

# Include a Makefile.local to override things, if found
-include Makefile.local

.PHONY: clean test verify build wheel sdist twine-upload dist install uninstall reinstall \
        environment remove-environment colima-start colima-reset \
        docker-build docker-build-toolchain docker-build-installation docker-build-runtime \
        docker-rebuild-toolchain docker-rebuild-installation docker-rebuild-runtime docker-rebuild-all \
        docker-interactive docker-remove docker-clean \
        smoke-test smoke-test-cli docker-smoke-test \
        compile-documentation repomix generate-history show-issues show-version-history open-github

# Clean up build artifacts and temporary files
clean:
	rm -rf *.o *.out *.log *.patch
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +

# Run Python unit tests using pytest
test:
	pytest -vv -p no:warnings

# Run the smoke test locally using the Python API
smoke-test:
	python -c "import $(MODULE_NAME); exit(0 if $(MODULE_NAME).test() else 1)"

# Run the smoke test locally via the installed CLI sub-command
smoke-test-cli:
	$(PACKAGE_NAME) test

# Verify the package installation and functionality via JET3
verify:
	python -c "from JET3 import verify; exit(0 if verify() else 1)"

# Build the Python wheel and source distribution
wheel:
	python -m build --wheel

sdist:
	python -m build --sdist

build: wheel sdist

# Upload the built package to PyPI using Twine
twine-upload:
	twine upload dist/*

# Clean, build, and upload the package
dist:
	make clean
	make build
	make twine-upload

# Install the package in editable mode with development dependencies
install:
	pip install -e .[dev]

# Uninstall the package
uninstall:
	pip uninstall -y $(PACKAGE_NAME)

# Reinstall the package (uninstall and then install)
reinstall:
	make uninstall
	make install

# Create a new Conda/Mamba environment with the specified Python version
environment:
	mamba create -y -n $(ENVIRONMENT_NAME) -c conda-forge python=$(PYTHON_VERSION)

# Remove the Conda/Mamba environment
remove-environment:
	mamba env remove -y -n $(ENVIRONMENT_NAME)

# Start Colima with the required settings to prevent Rosetta 2 crashes
colima-start:
	colima start --vm-type=vz --vz-rosetta=true --cpu 6 --memory 16 --disk 100

# Completely reset the Colima VM before starting to prevent vz/qemu driver hanging issues
colima-reset:
	colima delete -f
	colima start --vm-type=vz --vz-rosetta=true --cpu 6 --memory 16 --disk 100

# Build the Docker image (final runtime stage)
docker-build: docker-build-runtime

# Build the Docker image up to the 'toolchain' target stage
docker-build-toolchain:
	DOCKER_BUILDKIT=1 docker build --target toolchain $(DOCKER_BUILD_FLAGS) -t $(DOCKER_IMAGE_NAME):toolchain .

# Build the Docker image up to the 'build' target stage
docker-build-installation:
	DOCKER_BUILDKIT=1 docker build --target build $(DOCKER_BUILD_FLAGS) -t $(DOCKER_IMAGE_NAME):build .

# Build the Docker image up to the 'runtime' target stage
docker-build-runtime:
	DOCKER_BUILDKIT=1 docker build --target runtime $(DOCKER_BUILD_FLAGS) -t $(DOCKER_IMAGE_NAME):latest .

# Build the runtime image and execute smoke tests inside a container
docker-smoke-test: docker-build-runtime
	@echo "=== Running Container Smoke Tests ==="
	docker run --rm $(DOCKER_RUN_FLAGS) $(DOCKER_IMAGE_NAME):latest python -c "import $(MODULE_NAME); raise SystemExit(0 if $(MODULE_NAME).test() else 1)"
	docker run --rm $(DOCKER_RUN_FLAGS) $(DOCKER_IMAGE_NAME):latest $(PACKAGE_NAME) test
	docker run --rm $(DOCKER_RUN_FLAGS) -v "$(PWD)/tests:/tests:ro" $(DOCKER_IMAGE_NAME):latest pytest /tests/test_docker_smoke.py /tests/test_import_dependencies.py -p no:cacheprovider -p no:warnings -vv

# Granular cache-busting rebuilds (--no-cache-filter)
docker-rebuild-toolchain:
	DOCKER_BUILDKIT=1 docker build --no-cache-filter toolchain --target toolchain $(DOCKER_BUILD_FLAGS) -t $(DOCKER_IMAGE_NAME):toolchain .

docker-rebuild-installation:
	DOCKER_BUILDKIT=1 docker build --no-cache-filter build --target build $(DOCKER_BUILD_FLAGS) -t $(DOCKER_IMAGE_NAME):build .

docker-rebuild-runtime:
	DOCKER_BUILDKIT=1 docker build --no-cache-filter runtime --target runtime $(DOCKER_BUILD_FLAGS) -t $(DOCKER_IMAGE_NAME):latest .

docker-rebuild-all:
	DOCKER_BUILDKIT=1 docker build --no-cache --target runtime $(DOCKER_BUILD_FLAGS) -t $(DOCKER_IMAGE_NAME):latest .

# Run the Docker container interactively with the Fish shell
docker-interactive:
	docker run -it --rm $(DOCKER_RUN_FLAGS) $(DOCKER_IMAGE_NAME):latest /usr/bin/fish

# Remove the Docker image and stage tags
docker-remove:
	-docker rmi -f $(DOCKER_IMAGE_NAME):latest $(DOCKER_IMAGE_NAME):build $(DOCKER_IMAGE_NAME):toolchain 2>/dev/null || true

# Clean stopped containers, project images, and dangling layers
docker-clean: docker-remove
	docker image prune -f

# Compile the ATBD and User Guide from Markdown to PDF
compile-documentation:
	bash documentation/ECOv003_L3_L4_JET_ATBD.sh
	bash documentation/ECOv003_L3_L4_JET_User_Guide.sh

repomix:
	npx repomix -o $(PACKAGE_NAME)-repomix.xml \
		--include "README.md,makefile,pyproject.toml,Dockerfile,LICENSE,.gitignore,.github/**,ECOv003_L3T_L4T_JET/**,examples/**,performance/**,tests/**,documentation/**/*.sh,reproduce_aquasebs_blank.py" \
		--ignore "**/*.lock,notes/**,documentation/**/*.md,**/*.txt,**/*.pdf,**/*.jpeg,**/*.dat,**/*.ipynb,**/*.tex,**/Manifest.toml,*-repomix*.xml,*.patch"

generate-history:
	fish -c ' \
		git fetch --tags --quiet; \
		set first_commit (git rev-list --max-parents=0 HEAD | head -n 1); \
		set releases (gh release list --limit 1000 --json tagName,createdAt --jq "sort_by(.createdAt) | .[].tagName"); \
		begin; \
			echo "========================================"; \
			echo "REPOSITORY RELEASE TIMELINE"; \
			echo "========================================"; \
			gh release list --limit 1000; \
			echo ""; \
			if test (count $$releases) -ge 1; \
				set first_rel $$releases[1]; \
				echo "========================================"; \
				echo "INITIAL COMMIT ($$first_commit) -> FIRST RELEASE ($$first_rel)"; \
				echo "========================================"; \
				git log --reverse --stat -p $$first_rel -- "*.py" "pyproject.toml"; \
				echo ""; \
			end; \
			if test (count $$releases) -ge 2; \
				for i in (seq 2 (count $$releases)); \
					set prev_idx (math $$i - 1); \
					set prev $$releases[$$prev_idx]; \
					set curr $$releases[$$i]; \
					echo "========================================"; \
					echo "RELEASE COMMIT HISTORY: $$prev -> $$curr"; \
					echo "========================================"; \
					git log --reverse --stat -p $$prev..$$curr -- "*.py" "pyproject.toml"; \
					echo ""; \
				end; \
			end; \
			if test (count $$releases) -ge 1; \
				set latest_rel $$releases[-1]; \
				echo "========================================"; \
				echo "LATEST RELEASE ($$latest_rel) -> CURRENT WORKING TREE (HEAD + UNCOMMITTED)"; \
				echo "========================================"; \
				git log --reverse --stat -p $$latest_rel..HEAD -- "*.py" "pyproject.toml"; \
				echo ""; \
				git status -s -- "*.py" "pyproject.toml"; \
				echo ""; \
				git diff HEAD -- "*.py" "pyproject.toml"; \
			else; \
				echo "========================================"; \
				echo "INITIAL COMMIT ($$first_commit) -> CURRENT WORKING TREE"; \
				echo "========================================"; \
				git log --reverse --stat -p -- "*.py" "pyproject.toml"; \
				echo ""; \
				git status -s -- "*.py" "pyproject.toml"; \
				echo ""; \
				git diff HEAD -- "*.py" "pyproject.toml"; \
			end; \
		end > release_diffs.patch; \
	'

show-issues:
	gh issue list --state open --json number,title,body --template '{{range .}}## #{{.number}}: {{.title}}{{"\n\n"}}{{.body}}{{"\n\n---\n\n"}}{{end}}'

define VERSION_HISTORY_SCRIPT
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json, os, re, subprocess, tomllib, urllib.request

UPSTREAM_PACKAGES = [
    "JET3",
    "GEOS5FP",
    "BESS-JPL",
    "PM-JPL",
    "PTJPLSM",
    "STIC-JPL",
    "AquaSEBS",
    "FLiESANN",
    "verma-net-radiation",
    "ECOv003-granules",
    "ECOv003-exit-codes",
    "ECOv003-CMR",
    "rasters",
    "colored-logging",
    "ECOv003-L2T-STARS",
]

def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def fetch_pypi_history(pkg):
    req = urllib.request.Request(
        f"https://pypi.org/simple/{pkg}/",
        headers={"Accept": "application/vnd.pypi.simple.v1+json"},
    )
    version_times = {}
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.load(resp)
        prefix = re.sub(r"[-_.]+", "_", pkg).lower() + "-"
        for f in data.get("files", []):
            ut, fn = f.get("upload-time"), f.get("filename", "")
            if not ut or not fn.lower().startswith(prefix):
                continue
            rest = fn[len(prefix):]
            ver = rest.split("-")[0] if fn.endswith(".whl") else rest.removesuffix(".tar.gz").removesuffix(".zip")
            ts = parse_ts(ut)
            if ver not in version_times or ts < version_times[ver]:
                version_times[ver] = ts
    except Exception:
        with urllib.request.urlopen(f"https://pypi.org/pypi/{pkg}/json", timeout=15) as resp:
            data = json.load(resp)
        for ver, files in data.get("releases", {}).items():
            times = [parse_ts(f["upload_time_iso_8601"]) for f in files if f.get("upload_time_iso_8601")]
            if times:
                version_times[ver] = min(times)
    return pkg, sorted((ts, ver) for ver, ts in version_times.items())

def get_git_releases():
    tags = subprocess.check_output(
        ["git", "for-each-ref", "--sort=creatordate", "--format=%(refname:short)|%(creatordate:iso-strict)", "refs/tags"],
        text=True,
    ).strip().splitlines()
    rels = [(line.split("|")[0], parse_ts(line.split("|")[1])) for line in tags if line]
    head_ts = subprocess.check_output(["git", "show", "-s", "--format=%cI", "HEAD"], text=True).strip()
    rels.append(("HEAD", parse_ts(head_ts)))
    rel_filter = os.environ.get("RELEASE", "").strip()
    return [r for r in rels if not rel_filter or r[0] == rel_filter]

def get_declared_pins(rev):
    try:
        raw = subprocess.check_output(["git", "show", f"{rev}:pyproject.toml"], text=True, stderr=subprocess.DEVNULL)
        parsed = tomllib.loads(raw)
        deps = parsed.get("project", {}).get("dependencies", []) + parsed.get("project", {}).get("optional-dependencies", {}).get("dev", [])
    except Exception:
        return {}
    pins = {}
    for d in deps:
        s = d.strip()
        idx = 0
        while idx < len(s) and (s[idx].isalnum() or s[idx] in "_.-"):
            idx += 1
        if idx > 0:
            pins[s[:idx].lower().replace("_", "-")] = s[idx:].strip() or "*"
    return pins

releases = get_git_releases()
with ThreadPoolExecutor(max_workers=8) as pool:
    histories = dict(pool.map(fetch_pypi_history, UPSTREAM_PACKAGES))

print("| JET Release | JET Release Date (UTC) | Upstream Package | Latest Version at Release | Package Release Date (UTC) | Declared Pin |")
print("| :--- | :--- | :--- | :--- | :--- | :--- |")
for rev, jet_ts in releases:
    pins = get_declared_pins(rev)
    jet_date = jet_ts.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M")
    for pkg in UPSTREAM_PACKAGES:
        latest_ver, latest_date = "—", "—"
        for rel_ts, rel_ver in histories.get(pkg, []):
            if rel_ts <= jet_ts:
                latest_ver = rel_ver
                latest_date = rel_ts.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M")
            else:
                break
        declared = pins.get(pkg.lower().replace("_", "-"), "—")
        print(f"| **{rev}** | {jet_date} | `{pkg}` | `{latest_ver}` | {latest_date} | `{declared}` |")
endef
export VERSION_HISTORY_SCRIPT

show-version-history:
	@python -c "$$VERSION_HISTORY_SCRIPT"

open-github:
	gh browse -b $$(git branch --show-current)
