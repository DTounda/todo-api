"""Smoke tests: every script should parse and import without error.

These do not run the command line behaviour. They confirm there are no
syntax errors or broken imports, which is the cheapest possible safety net
and catches the most common breakages in a pull request.
"""
import pytest

from conftest import load_script

SCRIPTS = [
    "0-gather_data_from_an_API.py",
    "1-export_to_CSV.py",
    "2-export_to_JSON.py",
    "3-dictionary_of_list_of_dictionaries.py",
]


@pytest.mark.parametrize("filename", SCRIPTS)
def test_script_imports_cleanly(filename):
    module = load_script(filename)
    assert module is not None
