"""Forwards to pyeonclient, the Python bindings of the eOn client.

https://eondocs.org/user_guide/pyeonclient.html
"""

import warnings

from pyeonclient import *  # noqa: F403
from pyeonclient import __all__  # noqa: F401

warnings.warn(
    "eONpy only forwards to pyeonclient, use 'import pyeonclient'",
    DeprecationWarning,
    stacklevel=2,
)
