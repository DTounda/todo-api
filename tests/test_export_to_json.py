"""Tests for the export_to_json function in 2-export_to_JSON.py.

These tests mock the network layer, so they run fast and offline. They are
the kind of tests an internship reviewer can read and trust: each one states
one expected behaviour and checks it.
"""
import json
import os

import pytest

from conftest import load_script, FakeResponse


# Sample data that imitates what the JSONPlaceholder API returns.
SAMPLE_USER = {"username": "lesly", "name": "Lesly Nana"}
SAMPLE_TODOS = [
    {"title": "Write tests", "completed": True, "userId": 1},
    {"title": "Add CI pipeline", "completed": False, "userId": 1},
]


@pytest.fixture
def script(monkeypatch):
    """Load the script and replace requests.get with a controllable fake."""
    module = load_script("2-export_to_JSON.py")

    def fake_get(url, params=None):
        if "/users/" in url:
            return FakeResponse(SAMPLE_USER, status_code=200)
        return FakeResponse(SAMPLE_TODOS, status_code=200)

    monkeypatch.setattr(module.requests, "get", fake_get)
    return module


def test_creates_json_file_named_after_employee(script, tmp_path, monkeypatch):
    """The output file should be named <employee_id>.json."""
    monkeypatch.chdir(tmp_path)
    script.export_to_json(1)
    assert os.path.exists(tmp_path / "1.json")


def test_json_structure_is_keyed_by_employee_id(script, tmp_path, monkeypatch):
    """The top level key must be the employee id as a string."""
    monkeypatch.chdir(tmp_path)
    script.export_to_json(1)
    with open(tmp_path / "1.json") as handle:
        data = json.load(handle)
    assert list(data.keys()) == ["1"]


def test_each_task_has_the_expected_fields(script, tmp_path, monkeypatch):
    """Every task should carry task, completed and username fields."""
    monkeypatch.chdir(tmp_path)
    script.export_to_json(1)
    with open(tmp_path / "1.json") as handle:
        data = json.load(handle)
    first_task = data["1"][0]
    assert first_task == {
        "task": "Write tests",
        "completed": True,
        "username": "lesly",
    }


def test_all_todos_are_exported(script, tmp_path, monkeypatch):
    """The number of exported tasks must match the number returned."""
    monkeypatch.chdir(tmp_path)
    script.export_to_json(1)
    with open(tmp_path / "1.json") as handle:
        data = json.load(handle)
    assert len(data["1"]) == len(SAMPLE_TODOS)


def test_missing_user_exits_with_error(monkeypatch, tmp_path):
    """A non 200 user response should stop the program with a clear exit."""
    module = load_script("2-export_to_JSON.py")
    monkeypatch.chdir(tmp_path)

    def fake_get(url, params=None):
        return FakeResponse({}, status_code=404)

    monkeypatch.setattr(module.requests, "get", fake_get)
    with pytest.raises(SystemExit):
        module.export_to_json(999)
