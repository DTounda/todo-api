"""Shared test helpers for the alu-back-end API scripts.

The scripts live in the api/ directory and have number prefixed filenames
(for example 2-export_to_JSON.py), so they cannot be imported with a normal
import statement. This helper loads them by file path instead.
"""
import importlib.util
import os

API_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "api")


def load_script(filename):
    """Load a script from the api/ directory as a module object.

    The module level code runs on import, but the work inside each script
    is guarded by "if __name__ == __main__", so importing here is safe and
    only exposes the functions and constants we want to test.
    """
    path = os.path.join(API_DIR, filename)
    spec = importlib.util.spec_from_file_location("loaded_script", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FakeResponse:
    """A minimal stand in for a requests Response object."""

    def __init__(self, json_data, status_code=200):
        self._json_data = json_data
        self.status_code = status_code

    def json(self):
        return self._json_data
