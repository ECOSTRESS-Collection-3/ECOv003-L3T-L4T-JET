from .generate_L3T_L4T_JET_runconfig import generate_L3T_L4T_JET_runconfig
from .version import __version__

__author__ = "Gregory H. Halverson"
__all__ = [
    "__version__",
    "L3T_L4T_JET",
    "generate_L3T_L4T_JET_runconfig",
    "test",
]


def __getattr__(name: str):
    if name == "L3T_L4T_JET":
        from .ECOv003_L3T_L4T_JET import L3T_L4T_JET
        return L3T_L4T_JET
    if name == "test":
        from .smoke_test import test
        return test
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
