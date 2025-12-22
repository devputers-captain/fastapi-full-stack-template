# Pre-commit Hook Setup for Python Projects

## Introduction
This repository uses `pre-commit` to enforce code quality and formatting before commits. The pre-commit hooks ensure that code follows best practices and maintains consistency.

## Configuration
The hooks are defined in `.pre-commit-config.yaml`. Below is an example configuration:

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-json
      - id: check-toml
      - id: check-merge-conflict

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.7.0
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

## Usage

### Manually Running Pre-commit Hooks
To check all files manually stages file:
```bash
pre-commit run --hook-stage manual
```
To check all files manually stages file:
```bash
pre-commit run --hook-stage manual --all-files
```
To check specific files:
```bash
pre-commit run --hook-stage manual --files <filename>
```

To check specific folder:
```bash
pre-commit run --hook-stage manual --files $(find app/models/ -name "*.py")
```

**Note:** If you install dependencies using:
```bash
poetry install --no-dev
```
and later need to install all dependencies (including development dependencies), run:
```bash
poetry install
```

## Troubleshoot

If auto format on commit does not work
Please check below steps
```bash
poetry shell
```
```bash
pip show pre-commit
```
```bash
poetry install
```
or
```bash
pre-commit install
```
```bash
git add <your_file(s)>
```
Attempt a Commit:
```
git commit -m "Test commit"
```
