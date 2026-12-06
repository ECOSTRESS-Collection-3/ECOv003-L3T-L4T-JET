import logging
from unittest.mock import patch

from check_distribution import BlankOutputError
from ECOv003_exit_codes import BLANK_OUTPUT, UNCLASSIFIED_FAILURE_EXIT_CODE
from ECOv003_L3T_L4T_JET.constants import BIAS_CORRECT_FLIES_ANN, ZERO_COT_CORRECTION
from ECOv003_L3T_L4T_JET.ECOv003_L3T_L4T_JET import L3T_L4T_JET
from ECOv003_L3T_L4T_JET.main import build_parser, main
from ECOv003_L3T_L4T_JET.read_ECOv003_configuration import configure_pge_logging


def test_main_module_exports():
    assert callable(build_parser)
    assert callable(main)


def test_collection_3_baseline_constants():
    assert ZERO_COT_CORRECTION is True
    assert BIAS_CORRECT_FLIES_ANN is False


def test_blank_output_error_maps_to_blank_output_exit_code():
    with patch(
        "ECOv003_L3T_L4T_JET.ECOv003_L3T_L4T_JET.read_ECOv003_configuration",
        side_effect=BlankOutputError("variable Tn is a blank image"),
    ):
        exit_code = L3T_L4T_JET(runconfig_filename="dummy.xml")

    assert exit_code == BLANK_OUTPUT


def test_unhandled_exception_maps_to_unclassified_failure():
    with patch(
        "ECOv003_L3T_L4T_JET.ECOv003_L3T_L4T_JET.read_ECOv003_configuration",
        side_effect=RuntimeError("unexpected failure"),
    ):
        exit_code = L3T_L4T_JET(runconfig_filename="dummy.xml")

    assert exit_code == UNCLASSIFIED_FAILURE_EXIT_CODE


def test_netrc_warning_filter_suppresses_missing_netrc_messages(tmp_path):
    log_file = tmp_path / "test.log"
    configure_pge_logging(log_filename=str(log_file), strip_console=True)

    test_logger = logging.getLogger("gedi_canopy_height")
    test_logger.warning("netrc credentials not found for daac.ornl.gov")
    test_logger.warning("netrc credentials not found for urs.earthdata.nasa.gov")
    test_logger.warning("actual operational warning")

    log_contents = log_file.read_text(encoding="utf-8")
    assert "netrc credentials not found" not in log_contents
    assert "actual operational warning" in log_contents
