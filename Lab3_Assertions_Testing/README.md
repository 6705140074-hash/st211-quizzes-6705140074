# Lab 3 - Assertions and Pytest Features

Practice with collections, floating-point numbers,
shopping cart tests, markers, skips and expected failures.

Run the regular tests:

```bash
python -m pytest --ignore=test_strict.py
```

Check strict marker validation:

```bash
python -m pytest test_strict.py
```

The strict marker test intentionally demonstrates an error
when an unregistered marker is used.