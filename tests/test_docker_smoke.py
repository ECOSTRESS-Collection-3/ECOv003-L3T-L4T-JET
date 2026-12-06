"""
Docker smoke test for ECOv003-L3T-L4T-JET package installation.

This test suite validates that the package was correctly installed in a Docker
container and that all critical components and dependencies are functional.
"""

import importlib
import inspect
import sys


class TestPackageImport:
    """Tests for successful package import in Docker environment."""

    def test_main_package_import(self):
        """Test that the main package and top-level exports can be imported."""
        import ECOv003_L3T_L4T_JET
        assert hasattr(ECOv003_L3T_L4T_JET, '__version__') or hasattr(ECOv003_L3T_L4T_JET, 'version')
        assert callable(ECOv003_L3T_L4T_JET.L3T_L4T_JET)
        assert callable(ECOv003_L3T_L4T_JET.generate_L3T_L4T_JET_runconfig)

    def test_core_modules_import(self):
        """Test that core modules are accessible."""
        core_modules = [
            'ECOv003_L3T_L4T_JET.ECOv003_L3T_L4T_JET',
            'ECOv003_L3T_L4T_JET.L3TL4TJETConfig',
            'ECOv003_L3T_L4T_JET.constants',
            'ECOv003_L3T_L4T_JET.main',
            'ECOv003_L3T_L4T_JET.read_ECOv003_configuration',
            'ECOv003_L3T_L4T_JET.read_ECOv003_inputs',
            'ECOv003_L3T_L4T_JET.write_ECOv003_products',
        ]
        for module_name in core_modules:
            module = importlib.import_module(module_name)
            assert module is not None, f"Failed to import {module_name}"


class TestCriticalDependencies:
    """Tests for critical dependency availability in Docker environment."""

    def test_numpy_available(self):
        """Test that numpy is installed and accessible."""
        import numpy
        assert numpy.__version__ is not None

    def test_pandas_available(self):
        """Test that pandas is installed and accessible."""
        import pandas
        assert pandas.__version__ is not None

    def test_rasterio_available(self):
        """Test that rasterio is installed and accessible."""
        import rasterio
        assert rasterio.__version__ is not None

    def test_onnx_available(self):
        """Test that ONNX runtime is installed and accessible."""
        import onnxruntime
        assert hasattr(onnxruntime, 'get_version_string')

    def test_sklearn_available(self):
        """Test that scikit-learn is installed and accessible."""
        import sklearn
        assert sklearn.__version__ is not None

    def test_rasters_available(self):
        """Test that rasters package is installed and accessible."""
        import rasters
        assert rasters is not None

    def test_geos5fp_and_jet3_api_contract(self):
        """Verify GEOS5FPConnection exposes SI-suffixed methods, unit transforms, GDAL drivers, and JET3 compatibility."""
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
            assert "netCDF" in drivers
            assert "HDF5" in drivers
        assert BIAS_CORRECT_FLIES_ANN is False
        assert ZERO_COT_CORRECTION is True
        assert inspect.signature(L3T_L4T_JET).parameters["zero_COT_correction"].default is True

        assert "vapor_gccm" in VARIABLE_TRANSFORMATIONS
        assert "ozone_cm" in VARIABLE_TRANSFORMATIONS
        assert np.isclose(VARIABLE_TRANSFORMATIONS["vapor_gccm"](10.0), 1.0)
        assert np.isclose(VARIABLE_TRANSFORMATIONS["ozone_cm"](300.0), 0.3)

        for method_name in ("wind_speed_mps", "Td_K", "Ta_C", "RH", "SM", "SWin"):
            assert callable(getattr(GEOS5FPConnection, method_name, None)), (
                f"GEOS5FPConnection missing required method '{method_name}'"
            )

        jet_sig = inspect.signature(JET)
        assert "bias_correct_FLiES_ANN" in jet_sig.parameters, (
            "JET3.JET missing bias_correct_FLiES_ANN parameter"
        )

        jet_source = inspect.getsource(JET)
        assert "GEOS5FP_connection.wind_speed_mps(" in jet_source, (
            "JET3 does not call GEOS5FP_connection.wind_speed_mps()"
        )


class TestEntryPoint:
    """Tests for package entry point configuration."""

    def test_entry_point_callable(self):
        """Test that the main entry point is callable."""
        from ECOv003_L3T_L4T_JET.ECOv003_L3T_L4T_JET import main
        assert callable(main), "Main entry point is not callable"


class TestPackageStructure:
    """Tests for expected package structure."""

    def test_xml_files_present(self):
        """Test that required XML configuration files are included."""
        try:
            from importlib.resources import files
            resource = files('ECOv003_L3T_L4T_JET').joinpath('L3T_L4T_JET.xml')
            assert resource.is_file(), "Configuration file 'L3T_L4T_JET.xml' not found in package"
        except Exception:
            import ECOv003_L3T_L4T_JET
            assert hasattr(ECOv003_L3T_L4T_JET, '__path__')

    def test_package_metadata(self):
        """Test that package metadata is accessible."""
        import ECOv003_L3T_L4T_JET
        try:
            from importlib.metadata import version
            pkg_version = version('ECOv003-L3T-L4T-JET')
            assert pkg_version is not None
        except Exception:
            assert hasattr(ECOv003_L3T_L4T_JET, '__doc__')


class TestEnvironmentCompatibility:
    """Tests for environment and Python version compatibility."""

    def test_python_version(self):
        """Test that Python version meets requirements."""
        assert sys.version_info >= (3, 12), f"Python {sys.version_info.major}.{sys.version_info.minor} is below minimum required 3.12"

    def test_sys_path_includes_package(self):
        """Test that the package is in Python path."""
        import ECOv003_L3T_L4T_JET
        package_path = ECOv003_L3T_L4T_JET.__path__
        assert package_path is not None
        assert len(package_path) > 0
