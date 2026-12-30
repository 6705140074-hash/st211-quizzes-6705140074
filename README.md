# 192-211 Automated Software Testing

- Name: Aye Than Tin
- Student ID: 6705140074
- Program: Information Technology, Year 3
- University: Siam University

## Overview

This repository contains my lab exercises for the
Automated Software Testing course using Python and pytest.

## Lab Exercises

| Lab | Topics |
|---|---|
| [Lab 1](Lab1_Python_Testing_Basics) | Python testing basics, AAA pattern and exceptions |
| [Lab 2](Lab2_Effective_Testing) | Effective test cases, positive and negative testing, boundary values |
| [Lab 3](Lab3_Assertions_Testing) | Assertions, test organization, markers and expected failures |
| [Lab 4](Lab4_Fixture_Testing) | Fixtures, fixture scopes, setup and teardown |
| [Lab 5](Lab5_Mock_Testing) | Mock objects, patching, return values and side effects |
| [Lab 6](Lab6_Parameterized_Testing) | Parameterized testing, CSV and JSON data |
| [Roman Testing](Roman_Testing) | Roman numeral conversion and testing |
| [Coverage Testing](Coverage_Testing) | Statement and branch coverage |

## Installation

```bash
pip install pytest pytest-cov coverage
```

## Running Tests

Open the terminal inside the corresponding lab folder
and run:

```bash
python -m pytest -v
```

For Lab 3, run the following command to exclude the
intentional strict marker error:

```bash
python -m pytest -v --ignore=test_strict.py
```

To display a shorter test summary:

```bash
python -m pytest -q
```

## Code Coverage

Open the Coverage Testing folder:

```bash
cd Coverage_Testing
```

Run the basic shipping tests:

```bash
python -m pytest test_shipping.py --cov=shipping
```

Run the complete coverage tests:

```bash
python -m pytest --cov=shipping --cov-branch --cov-report=term-missing
```