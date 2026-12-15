"""The terminal browser resolves URLs through the libfsspec every extension in the process shares."""

from ctypes import CDLL, c_void_p
from sys import platform

import fsspec_rs
import pytest
from fsspec_data import fsspec_data as data_native

from fsspec_browser.fsspec_browser import linked_to_libfsspec


def test_browser_shares_the_registry_with_fsspec_rs():
    assert linked_to_libfsspec() == fsspec_rs.fsspec_rs.linked_to_libfsspec()


@pytest.mark.skipif(platform == "win32", reason="Windows does not resolve imports through a DLL handle")
def test_extension_links_the_shared_data_registry():
    from fsspec_browser import fsspec_browser as native

    if not native.linked_to_libfsspec():
        pytest.skip("direct build")

    def registry(module):
        get_registry = CDLL(module.__file__).fsspec_data_registry_v1
        get_registry.restype = c_void_p
        return get_registry()

    handle = registry(data_native)
    assert handle
    assert registry(native) == handle
