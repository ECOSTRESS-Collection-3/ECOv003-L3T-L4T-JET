"""
Smoke test module for ECOv003-L3T-L4T-JET package.

Provides a top-level test() function to validate package installation
and environment compatibility.
"""

import importlib
import inspect
import sys
from unittest.mock import MagicMock


def test() -> bool:
    """
    Run smoke tests to validate package installation and environment compatibility.
    """
    print("=" * 70)
    print("ECOv003-L3T-L4T-JET Package Smoke Test")
    print("=" * 70)
    print()

    all_passed = True

    # Test 1: Python version
    print("[TEST] Python Version Compatibility")
    if sys.version_info < (3, 12):
        print(f"  ✗ FAIL: Python {sys.version_info.major}.{sys.version_info.minor} is below minimum required 3.12")
        all_passed = False
    else:
        print(f"  ✓ PASS: Python {sys.version_info.major}.{sys.version_info.minor}")
    print()

    # Test 2: Package import & top-level exports
    print("[TEST] Main Package Import & Exports")
    try:
        import ECOv003_L3T_L4T_JET
        assert callable(ECOv003_L3T_L4T_JET.L3T_L4T_JET), "L3T_L4T_JET is not callable"
        assert callable(ECOv003_L3T_L4T_JET.generate_L3T_L4T_JET_runconfig), (
            "generate_L3T_L4T_JET_runconfig is not callable"
        )
        print("  ✓ PASS: ECOv003_L3T_L4T_JET and top-level exports imported successfully")
    except Exception as e:
        print(f"  ✗ FAIL: Failed to import ECOv003_L3T_L4T_JET exports: {e}")
        all_passed = False
    print()

    # Test 3: Core modules
    print("[TEST] Core Modules Import")
    core_modules = [
        'ECOv003_L3T_L4T_JET.ECOv003_L3T_L4T_JET',
        'ECOv003_L3T_L4T_JET.L3TL4TJETConfig',
        'ECOv003_L3T_L4T_JET.constants',
        'ECOv003_L3T_L4T_JET.generate_L3T_L4T_JET_runconfig',
        'ECOv003_L3T_L4T_JET.main',
        'ECOv003_L3T_L4T_JET.read_ECOv003_configuration',
        'ECOv003_L3T_L4T_JET.read_ECOv003_inputs',
        'ECOv003_L3T_L4T_JET.runconfig',
        'ECOv003_L3T_L4T_JET.write_ECOv003_products',
    ]
    core_ok = True
    for module_name in core_modules:
        try:
            importlib.import_module(module_name)
            print(f"  ✓ {module_name}")
        except ImportError as e:
            print(f"  ✗ {module_name}: {e}")
            core_ok = False
            all_passed = False
    if core_ok:
        print("  ✓ PASS: All core modules imported")
    else:
        print("  ✗ FAIL: Some core modules failed to import")
    print()

    # Test 4: Critical dependencies
    print("[TEST] Critical Dependencies")
    dependencies = {
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'rasterio': 'Rasterio',
        'onnx': 'ONNX',
        'onnxruntime': 'ONNX Runtime',
        'sklearn': 'scikit-learn',
        'skl2onnx': 'skl2onnx',
        'rasters': 'Rasters',
        'JET3': 'JET3',
        'ECOv003_granules': 'ECOv003 Granules',
        'ECOv003_exit_codes': 'ECOv003 Exit Codes',
        'GEOS5FP': 'GEOS5FP',
    }
    deps_ok = True
    for module_name, display_name in dependencies.items():
        try:
            mod = importlib.import_module(module_name)
            version_str = getattr(mod, '__version__', 'unknown')
            print(f"  ✓ {display_name} ({version_str})")
        except ImportError as e:
            print(f"  ✗ {display_name}: {e}")
            deps_ok = False
            all_passed = False
    if deps_ok:
        print("  ✓ PASS: All critical dependencies available")
    else:
        print("  ✗ FAIL: Some dependencies are missing")
    print()

    # Test 5: Entry point
    print("[TEST] Entry Point")
    try:
        from ECOv003_L3T_L4T_JET.ECOv003_L3T_L4T_JET import main
        if callable(main):
            print("  ✓ PASS: Main entry point is callable")
        else:
            print("  ✗ FAIL: Main entry point is not callable")
            all_passed = False
    except ImportError as e:
        print(f"  ✗ FAIL: Could not import main entry point: {e}")
        all_passed = False
    print()

    # Test 6: Package metadata
    print("[TEST] Package Metadata")
    try:
        from importlib.metadata import version
        pkg_version = version('ECOv003-L3T-L4T-JET')
        print(f"  ✓ PASS: Package version: {pkg_version}")
    except Exception as e:
        print(f"  ✗ FAIL: Could not access package metadata: {e}")
        all_passed = False
    print()

    # Test 7: Upstream API, GDAL driver & Collection 3 baseline invariants
    print("[TEST] Upstream API, GDAL Drivers & Collection 3 Baseline Invariants")
    try:
        import numpy as np
        import rasterio
        from GEOS5FP import GEOS5FPConnection
        from GEOS5FP.constants import VARIABLE_TRANSFORMATIONS
        from JET3 import JET
        from ECOv003_L3T_L4T_JET import L3T_L4T_JET
        from ECOv003_L3T_L4T_JET.constants import (
            BIAS_CORRECT_FLIES_ANN,
            ZERO_COT_CORRECTION,
        )

        with rasterio.Env() as env:
            drivers = env.drivers()
            assert "netCDF" in drivers, "GDAL netCDF driver unavailable"
            assert "HDF5" in drivers, "GDAL HDF5 driver unavailable"
        print("  ✓ GDAL netCDF and HDF5 drivers available")

        assert BIAS_CORRECT_FLIES_ANN is False, (
            "BIAS_CORRECT_FLIES_ANN must be False in PGE constants to match Collection 3 baseline"
        )
        assert ZERO_COT_CORRECTION is True, (
            "ZERO_COT_CORRECTION must be True in PGE constants to match Collection 3 baseline"
        )
        assert inspect.signature(L3T_L4T_JET).parameters["zero_COT_correction"].default is True, (
            "L3T_L4T_JET default zero_COT_correction must be True"
        )
        print("  ✓ BIAS_CORRECT_FLIES_ANN is False and ZERO_COT_CORRECTION is True")

        assert "vapor_gccm" in VARIABLE_TRANSFORMATIONS, "GEOS5FP missing vapor_gccm unit transformation"
        assert "ozone_cm" in VARIABLE_TRANSFORMATIONS, "GEOS5FP missing ozone_cm unit transformation"
        assert np.isclose(VARIABLE_TRANSFORMATIONS["vapor_gccm"](10.0), 1.0), (
            "GEOS5FP vapor_gccm transformation did not scale kg/m^2 to g/cm^2"
        )
        assert np.isclose(VARIABLE_TRANSFORMATIONS["ozone_cm"](300.0), 0.3), (
            "GEOS5FP ozone_cm transformation did not scale Dobson Units to cm"
        )
        print("  ✓ GEOS5FP vapor_gccm (/10) and ozone_cm (/1000) unit transformations verified")

        required_geos5fp_methods = ("wind_speed_mps", "Td_K", "Ta_C", "RH", "SM", "SWin")
        missing_methods = [
            m for m in required_geos5fp_methods if not callable(getattr(GEOS5FPConnection, m, None))
        ]
        if missing_methods:
            print(f"  ✗ FAIL: GEOS5FPConnection missing expected methods: {missing_methods}")
            all_passed = False
        else:
            print(f"  ✓ GEOS5FPConnection exposes {required_geos5fp_methods}")

        jet_sig = inspect.signature(JET)
        if "bias_correct_FLiES_ANN" not in jet_sig.parameters:
            print("  ✗ FAIL: JET3.JET missing bias_correct_FLiES_ANN parameter")
            all_passed = False
        else:
            print("  ✓ JET3.JET exposes bias_correct_FLiES_ANN parameter")

        jet_source = inspect.getsource(JET)
        if "GEOS5FP_connection.wind_speed_mps(" not in jet_source:
            print("  ✗ FAIL: JET3 does not call GEOS5FP_connection.wind_speed_mps()")
            all_passed = False
        else:
            print("  ✓ JET3 uses wind_speed_mps()")

        mock_geos = MagicMock(spec=GEOS5FPConnection)
        dummy_grid = np.ones((2, 2), dtype=np.float32)
        mock_geos.wind_speed_mps.return_value = dummy_grid * 2.5
        mock_geos.Ta_C.return_value = dummy_grid * 25.0
        mock_geos.RH.return_value = dummy_grid * 0.5
        mock_geos.SM.return_value = dummy_grid * 0.25
        mock_geos.Td_K.return_value = dummy_grid * 287.15
        mock_geos.SWin.return_value = dummy_grid * 750.0

        assert callable(mock_geos.wind_speed_mps)
        assert callable(mock_geos.Td_K)
        assert callable(mock_geos.SWin)
        print("  ✓ PASS: Upstream GEOS5FP / JET3 API & unit contracts verified")
    except Exception as e:
        print(f"  ✗ FAIL: Upstream API compatibility check failed: {e}")
        all_passed = False
    print()

    print("=" * 70)
    if all_passed:
        print("✓ ALL SMOKE TESTS PASSED")
        print("=" * 70)
        return True
    else:
        print("✗ SOME SMOKE TESTS FAILED")
        print("=" * 70)
        return False


if __name__ == '__main__':
    success = test()
    sys.exit(0 if success else 1)
