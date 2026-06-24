# todo-api

A small set of Python scripts that read employee to-do data from a public REST
API (JSONPlaceholder) and export it to CSV and JSON. The project is built with a
testing, linting and containerisation workflow so it runs the same way on any
machine and on continuous integration.

## What the scripts do

All scripts live in the `api/` directory.

| Script | Purpose |
| --- | --- |
| `0-gather_data_from_an_API.py` | Prints a to-do completion summary for one employee. |
| `1-export_to_CSV.py` | Exports one employee's tasks to a CSV file. |
| `2-export_to_JSON.py` | Exports one employee's tasks to a JSON file keyed by employee id. |
| `3-dictionary_of_list_of_dictionaries.py` | Exports every employee's tasks to a single JSON file. |

## Running a script

```bash
pip install -r requirements.txt
python3 api/0-gather_data_from_an_API.py 1
```

## Engineering workflow

This project is set up the way a production codebase would be.

### Tests

The data transformation logic is covered by unit tests that mock the network
layer, so the suite runs fast and offline.

```bash
pip install -r requirements-dev.txt
pytest
```

To see coverage:

```bash
pytest --cov=api --cov-report=term-missing
```

Current coverage focuses on the core export logic in `2-export_to_JSON.py`
(around 68 percent of that file). The command line entry points and the two
remaining scripts are the next targets for additional tests.

### Linting

Code style is checked with flake8 to keep the codebase consistent.

```bash
flake8 api tests --max-line-length=100
```

### Continuous integration

Every push and pull request to `main` runs the lint and test steps automatically
through GitHub Actions. The workflow is defined in `.github/workflows/ci.yml`.

### Docker

The project ships with a `Dockerfile` so it can run in a clean, reproducible
container without installing anything on the host.

```bash
docker build -t todo-api .
docker run --rm todo-api api/2-export_to_JSON.py 2
```

## Project structure

```
todo-api/
  api/                     the scripts
  tests/                   pytest suite and shared fixtures
  .github/workflows/ci.yml continuous integration pipeline
  Dockerfile               container image definition
  requirements.txt         runtime dependency
  requirements-dev.txt     test and lint dependencies
  pytest.ini               test configuration
```
