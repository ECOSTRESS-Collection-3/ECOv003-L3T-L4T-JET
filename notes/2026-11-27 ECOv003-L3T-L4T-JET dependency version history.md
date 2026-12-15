# ECOSTRESS Collection 3 Forward-Processing: Deployed Package Dependency Report

**Repository:** `ecostress-level-2-3-4` (`ecostress-level34-application`)  
**Registry Path:** `artifactory.jpl.nasa.gov:16001/gov/nasa/jpl/ecostress/sds/pge-v3/eco-level-2-3-4-application`  
**Generated:** November 27, 2026

---

## 1. Executive Summary & Operational Baselines

ECOSTRESS Collection 3 forward processing spans two major runtime baselines, separated by the **Suomi NPP VIIRS decommissioning on November 2, 2026**:

1. **Late-2025 Forward-Processing Baseline (`v1.7.1`, Commit `013ebae`):**
   - **Runtime:** Python `3.11` (`/opt/conda`) + Julia `1.11.5` (`STARSDataFusion` `1.0.1`, `VNP43NRT` `0.1.0`).
   - **Operational Window:** Deployed November–December 2025 and operated continuously in production for ~11 months until Suomi NPP VIIRS ceased operations on November 2, 2026.
2. **JPSS Transition & Current Production Baseline (`v1.13.0` / `v1.14.0`):**
   - **Runtime:** Python `3.12` (`>=3.12, <3.14`) with `conda-forge` scientific/GDAL constraints (`libgdal-netcdf`, `libgdal-hdf5`) and compiled Rust extensions (`_stars_rust`), retiring Julia and `VNP43NRT` in favor of JPSS (`VCD43NRT`).

---

## 2. Core PGE & Evapotranspiration (ET) Model Versions

| Package Name | `v1.7.1` Baseline (`python < 3.12`) | `v1.14.0` Baseline (`python >= 3.12`) | Subsystem / Role |
| :--- | :--- | :--- | :--- |
| **`ecov003-l3t-l4t-jet`** | `1.13.0` | `1.23.0` | Level 3T/4T JET PGE Wrapper & CLI |
| **`ecov003-l2t-stars`** | `1.11.0` | `1.19.0` | Level 2T STARS Data Fusion PGE |
| **`jet3`** | *—* | `3.3.0` | Core JET Ensemble Orchestration Library |
| **`bess-jpl`** | `1.20.1` | *—* *(see `a`–`e` lock)* | Breathing Earth System Simulator (BESS-JPL) |
| **`pm-jpl`** | `1.7.0` | `1.11.0` | Penman-Monteith JPL (PM-JPL) |
| **`ptjpl`** | `1.8.1` | `1.8.1` | Priestley-Taylor JPL (PT-JPL) |
| **`ptjplsm`** | `1.9.0` | `1.10.0` | Priestley-Taylor JPL Soil Moisture (PT-JPL-SM) |
| **`stic-jpl`** | `1.4.0` | `1.6.0` | Surface Temperature Initiated Closure (STIC-JPL) |
| **`aquasebs`** | `1.1.0` | *—* *(see `a`–`e` lock)* | Aquatic Surface Energy Balance System |
| **`verma-net-radiation`** | `1.9.0` | `1.11.0` | Net Radiation Model |
| **`fliesann`** | `2.2.1` | `2.13.1` | FLiES-ANN Solar Radiation Model |
| **`geos5fp`** | `1.3.2` | `2.27.0` | GEOS-5 FP Meteorological Assimilation |
| **`vcd43nrt`** | *—* | `1.6.0` | JPSS VIIRS NRT Surface Reflectance/Albedo |
| **`rasters`** | `1.14.0` | `1.21.0` | Geospatial Raster I/O & COG Processing |

---

## 3. Complete Resolved Python Package Inventory

The table below consolidates all resolved Python package versions extracted from the `uv.lock` resolution across both Python `< 3.12` (`v1.7.1`) and Python `>= 3.12` (`v1.14.0`) environment markers.

| Package | `v1.7.1` (`python < 3.12`) | `v1.14.0` (`python >= 3.12`) |
| :--- | :--- | :--- |
| `absl-py` | `2.3.0` | `2.3.0` |
| `affine` | `2.4.0` | `2.4.0` |
| `aiobotocore` | `2.23.1` | `2.23.1` |
| `aiohappyeyeballs` | `2.6.1` | `2.6.1` |
| `aiohttp` | `3.12.14` | `3.12.14` |
| `aioitertools` | `0.12.0` | `0.12.0` |
| `aiosignal` | `1.4.0` | `1.4.0` |
| `aquasebs` | `1.1.0` | *—* |
| `astropy` | `7.1.0` | `7.1.0` |
| `astropy-iers-data` | `0.2025.6.9.0.39.3` | `0.2025.6.9.0.39.3` |
| `astunparse` | `1.6.3` | `1.6.3` |
| `attrs` | `25.3.0` | `25.3.0` |
| `beautifulsoup4` | `4.13.4` | `4.13.4` |
| `bess-jpl` | `1.20.1` | *—* |
| `blosc2` | `3.8.0` | `3.8.0` |
| `botocore` | `1.38.46` | `1.38.46` |
| `bounded-pool-executor` | `0.0.3` | `0.0.3` |
| `cachetools` | `5.5.2` | `5.5.2` |
| `carlson-fractional-vegetation-cover` | `1.0.1` | `1.0.1` |
| `carlson-leaf-area-index` | `1.1.0` | `1.1.0` |
| `certifi` | `2025.7.14` | `2025.7.14` |
| `cftime` | `1.6.4` | `1.6.4` |
| `charset-normalizer` | `3.4.0` | `3.4.0` |
| `check-distribution` | `1.1.0` | `1.1.0` |
| `click` | `8.2.1` | `8.2.1` |
| `click-plugins` | `1.1.1.2` | `1.1.1.2` |
| `cligj` | `0.7.2` | `0.7.2` |
| `colorama` | `0.4.6` | `0.4.6` |
| `colored-logging` | `1.0.1` | `1.0.1` |
| `configobj` | `5.0.9` | `5.0.9` |
| `contourpy` | `1.3.2` | `1.3.2` |
| `cycler` | `0.12.1` | `0.12.1` |
| `daylight-evapotranspiration` | `1.3.4` | `1.3.4` |
| `defusedxml` | `0.7.1` | `0.7.1` |
| `donfig` | `0.8.1.post1` | `0.8.1.post1` |
| `earthaccess` | `0.14.0` | `0.14.0` |
| `ecostress-level-2-3-4` | `0.2.0` | `1.14.0` |
| `ecov002-calval-tables` | `1.9.0` | `1.9.0` |
| `ecov002-cmr` | `1.1.0` | `1.1.0` |
| `ecov002-granules` | `1.2.1` | `1.2.1` |
| `ecov003-cmr` | *—* | `1.4.0` |
| `ecov003-exit-codes` | `1.1.0` | `1.2.0` |
| `ecov003-granules` | `1.13.1` | `1.14.0` |
| `ecov003-l2t-stars` | `1.11.0` | `1.19.0` |
| `ecov003-l3t-l4t-jet` | `1.13.0` | `1.23.0` |
| `filelock` | *—* | `4.3.2` |
| `flatbuffers` | `25.2.10` | `25.12.19` |
| `fliesann` | `2.2.1` | `2.13.1` |
| `fonttools` | `4.59.0` | `4.59.0` |
| `formulaic` | *—* | `1.2.2` |
| `frozenlist` | `1.7.0` | `1.7.0` |
| `fsspec` | `2025.7.0` | `2025.7.0` |
| `gast` | `0.4.0` | `0.4.0` |
| `gedi-canopy-height` | `1.2.1` | `1.2.1` |
| `geojson` | `3.2.0` | `3.2.0` |
| `geomet` | `1.1.0` | `1.1.0` |
| `geopandas` | `1.1.1` | `1.1.1` |
| `geos5fp` | `1.3.2` | `2.27.0` |
| `google-auth` | `2.40.3` | *—* |
| `google-auth-oauthlib` | `1.2.2` | *—* |
| `google-pasta` | `0.2.0` | `0.2.0` |
| `grpcio` | `1.73.1` | `1.73.1` |
| `h5py` | `3.14.0` | `3.14.0` |
| `harmonized-landsat-sentinel` | `2.1.0` | `2.4.0` |
| `html2text` | `2025.4.15` | `2025.4.15` |
| `idna` | `3.10` | `3.10` |
| `imageio` | `2.37.0` | `2.37.0` |
| `importlib-resources` | `6.5.2` | `6.5.2` |
| `iniconfig` | `2.1.0` | `2.1.0` |
| `interface-meta` | *—* | `2.0.1` |
| `jet3` | *—* | `3.3.0` |
| `jmespath` | `1.0.1` | `1.0.1` |
| `joblib` | `1.5.1` | `1.5.1` |
| `keras` | `2.15.0` | `3.15.1` |
| `kiwisolver` | `1.4.8` | `1.4.8` |
| `koppengeiger` | `1.1.0` | `1.1.0` |
| `lazy-loader` | `0.4` | `0.4` |
| `libclang` | `18.1.1` | `18.1.1` |
| `markdown` | `3.8.2` | *—* |
| `markdown-it-py` | *—* | `4.3.0` |
| `markupsafe` | `3.0.2` | *—* |
| `matplotlib` | `3.10.3` | `3.10.9` |
| `mcd12c1-2019-v006` | `1.0.1` | `1.0.1` |
| `mdurl` | *—* | `0.1.2` |
| `meteorology-conversion` | `1.0.3` | `1.0.3` |
| `mgrs` | `1.4.6` | `1.4.6` |
| `ml-dtypes` | `0.3.2` | `0.7.0` |
| `modisci` | `1.4.0` | `1.4.0` |
| `modland` | `1.1.2` | `1.2.0` |
| `monte-carlo-sensitivity` | `1.4.0` | `1.9.1` |
| `msgpack` | `1.1.1` | `1.1.1` |
| `msgpack-numpy` | `0.4.8` | `0.4.8` |
| `multidict` | `6.6.3` | `6.6.3` |
| `multimethod` | `2.0` | `2.0` |
| `multiprocess` | *—* | `0.70.19` |
| `namex` | *—* | `0.1.0` |
| `narwhals` | *—* | `2.29.0` |
| `nasadem` | `1.5.0` | `2.2.1` |
| `ndindex` | `1.10.0` | `1.10.0` |
| `netcdf4` | `1.7.2` | `1.7.2` |
| `networkx` | `3.5` | `3.5` |
| `numexpr` | `2.12.1` | `2.12.1` |
| `numpy` | `1.26.4` | `2.5.5` *(2.5.4 in conda-forge)* |
| `oauthlib` | `3.3.1` | *—* |
| `onnx` | *—* | `1.23.2` |
| `onnxruntime` | *—* | `1.31.1` |
| `opt-einsum` | `3.4.0` | `3.4.0` |
| `optree` | *—* | `0.20.0` |
| `packaging` | `24.2` | `24.2` |
| `pandas` | `2.3.1` | `3.1.1` |
| `patsy` | *—* | `1.0.3` |
| `pillow` | `11.3.0` | `11.3.0` |
| `platformdirs` | `4.3.6` | `4.3.6` |
| `pluggy` | `1.5.0` | `1.5.0` |
| `pm-jpl` | `1.7.0` | `1.11.0` |
| `pooch` | *—* | `1.9.0` |
| `pqdm` | `0.2.0` | `0.2.0` |
| `priestley-taylor` | `1.1.3` | `1.1.3` |
| `propcache` | `0.3.1` | `0.3.1` |
| `protobuf` | `4.25.8` | `7.36.2` |
| `ptjpl` | `1.8.1` | `1.8.1` |
| `ptjplsm` | `1.9.0` | `1.10.0` |
| `py-cpuinfo` | `9.0.0` | `9.0.0` |
| `pyarrow` | *—* | `26.0.1` |
| `pyasn1` | `0.6.1` | *—* |
| `pyasn1-modules` | `0.4.2` | *—* |
| `pyerfa` | `2.0.1.5` | `2.0.1.5` |
| `pygments` | `2.19.2` | `2.19.2` |
| `pykdtree` | `1.4.2` | `1.4.2` |
| `pyogrio` | `0.11.0` | `0.11.0` |
| `pyparsing` | `3.2.3` | `3.2.3` |
| `pyproj` | `3.7.1` | `3.7.1` |
| `pyresample` | `1.34.2` | `1.34.2` |
| `pytest` | `8.4.1` | `8.4.1` |
| `python-cmr` | `0.13.0` | `0.13.0` |
| `python-dateutil` | `2.9.0.post0` | `2.9.0.post0` |
| `pytictoc` | `1.5.3` | `1.5.3` |
| `pytz` | `2025.2` | *—* |
| `pyyaml` | `6.0.2` | `6.0.2` |
| `rasterio` | `1.4.3` | `1.5.2` |
| `rasters` | `1.14.0` | `1.21.0` |
| `requests` | `2.32.4` | `2.32.4` |
| `requests-oauthlib` | `2.0.0` | *—* |
| `rich` | *—* | `15.0.0` |
| `rsa` | `4.9.1` | *—* |
| `s3fs` | `2025.7.0` | `2025.7.0` |
| `salib` | *—* | `1.6.0` |
| `scikit-image` | `0.25.2` | `0.26.0` |
| `scikit-learn` | `1.7.1` | `1.9.1` |
| `scipy` | `1.16.0` | `1.18.1` |
| `seaborn` | `0.13.2` | `0.13.2` |
| `sebal-soil-heat-flux` | `1.0.1` | `1.0.1` |
| `sentinel-tiles` | `1.0.2` | `1.1.1` |
| `sentinelsat` | `1.2.1` | `1.2.1` |
| `setuptools` | `80.9.0` | `80.9.0` |
| `shapely` | `2.1.1` | `2.2.0` |
| `six` | `1.17.0` | `1.17.0` |
| `skl2onnx` | *—* | `1.20.0` |
| `soil-capacity-wilting` | `1.2.0` | `1.2.0` |
| `solar-apparent-time` | `1.5.4` | `1.5.4` |
| `soupsieve` | `2.7` | `2.7` |
| `statsmodels` | *—* | `0.15.0` |
| `stic-jpl` | `1.4.0` | `1.6.0` |
| `sun-angles` | `1.7.0` | `1.7.0` |
| `tables` | `3.10.2` | `3.10.2` |
| `tenacity` | *—* | `9.2.1` |
| `tensorboard` | `2.15.2` | *—* |
| `tensorflow` | `2.15.1` | `2.21.0` |
| `termcolor` | `3.1.0` | `3.1.0` |
| `threadpoolctl` | `3.6.0` | `3.6.0` |
| `tifffile` | `2025.6.11` | `2025.6.11` |
| `tinynetrc` | `1.3.1` | `1.3.1` |
| `tqdm` | `4.67.0` | `4.67.0` |
| `typing-extensions` | `4.14.1` | `4.14.1` |
| `tzdata` | `2025.2` | *—* |
| `untangle` | `1.2.1` | `1.3.1` |
| `urllib3` | `2.5.0` | `2.5.0` |
| `vcd43nrt` | *—* | `1.6.0` |
| `verma-net-radiation` | `1.9.0` | `1.11.0` |
| `werkzeug` | `3.1.3` | *—* |
| `wheel` | `0.45.0` | `0.45.0` |
| `wrapt` | `1.14.1` *(py < 3.13)* | `1.17.3` *(py >= 3.13)* |
| `xarray` | *—* | `2026.9.0` |
| `xmltodict` | `0.14.2` | `1.0.4` |
| `yarl` | `1.20.1` | `1.20.1` |

---

## 4. `v1.7.1` Julia Environment Manifest (`julia_env/Manifest.toml`)

In the late-2025 `v1.7.1` deployment, `ECOv003-L2T-STARS` executed data fusion through Julia `1.11.5` (`JULIA_CPU_TARGET=generic;cascadelake`) with the following primary packages (retired in `v1.12.0` upon migrating to `_stars_rust`):

| Julia Package | Version | UUID |
| :--- | :--- | :--- |
| **`STARSDataFusion`** | `1.0.1` | `70ccc657-289f-4534-a407-e03a16fd1153` |
| **`VNP43NRT`** | `0.1.0` *(local path)* | `ebab2807-db99-43b5-90ec-49665e98c321` |
| **`Rasters`** | `0.14.5` | `a3a2b9e3-a471-40c9-b274-f788e487c689` |
| **`ArchGDAL`** | `0.10.8` | `c9ce4bd3-c3d5-55b8-8973-c0e20141b8c3` |
| **`GDAL`** | `1.10.0` (`GDAL_jll` `302.1000.300+0`) | `add2ef01-049f-52c4-9ee2-e494f65e021a` |
| **`DimensionalData`** | `0.29.18` | `0703355e-b756-11e9-17c0-8b28908087d0` |
| **`GeoDataFrames`** | `0.3.13` | `62cb38b5-d8d2-4862-a48e-6a340996859f` |
| **`HDF5`** | `0.17.2` (`HDF5_jll` `1.14.6+0`) | `f67ccb44-e63f-5c2f-98bd-6dc0ccc4ba2f` |
| **`NetCDF_jll`** | `401.900.300+0` | `7243133f-43d8-5620-bbf4-c2c921802cf3` |
| **`PROJ_jll`** | `902.600.200+0` | `58948b4f-47e0-5654-a9ad-f609743f8632` |
| **`Plots`** | `1.40.16` | `91a5bcdd-55d7-5caf-9e0b-520d859cae80` |