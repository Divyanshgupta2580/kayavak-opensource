# kaya (Python)

The Python implementation of kaya, built with [Click](https://click.palletsprojects.com/). See the
[project README](../README.md) for what kaya is, and [CONTRIBUTING](../CONTRIBUTING.md) for how to work on it.

```text
cd python
python -m venv .venv && . .venv/bin/activate
pip install -e . pytest ruff
pytest            # includes every conformance case in ../spec/cases
```
