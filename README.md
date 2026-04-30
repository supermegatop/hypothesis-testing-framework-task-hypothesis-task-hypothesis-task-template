# Hypothesis Practice Assignment

This assignment is about **property-based testing** in Python with [Hypothesis](https://hypothesis.readthedocs.io/).

You will write three tests:

1. **Easy**: a property test for reversing a list twice.
2. **Medium**: property tests for a tag-normalization function.
3. **Hard**: a small stateful test for a bank account.

The implementation code is already provided in `src/hypothesis_assignment/targets.py`.
Your job is to write Hypothesis tests in the files inside `tests/`.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e ".[test]"
```

## Run tests locally

```bash
pytest
```

## Files you should edit

Edit only these files:

```text
tests/test_01_easy_reverse.py
tests/test_02_medium_normalize_tags.py
tests/test_03_hard_bank_account_stateful.py
```

Do **not** edit:

```text
src/hypothesis_assignment/targets.py
tests/test_99_contract.py
.github/workflows/classroom.yml
```

## Task 1: Easy

Write a Hypothesis test for this property:

> Reversing a list twice returns the original list.

Use:

```python
@given(st.lists(st.integers()))
```

## Task 2: Medium

Write a Hypothesis test for `normalize_tags(tags)`.

The function should:

- strip whitespace;
- lowercase tags;
- remove empty tags;
- remove duplicates;
- return tags in sorted order.

Your test should check several properties, not just one example.

## Task 3: Hard

Write a small stateful test for `BankAccount`.

The account supports:

- `deposit(amount)`;
- `withdraw(amount)`;
- `balance`.

Your state machine should keep a simple model balance and compare it with the real object.

Use:

```python
RuleBasedStateMachine
@rule
@invariant
```

## Grading

The GitHub Classroom workflow gives points for each task:

- Easy: 20 points
- Medium: 35 points
- Hard: 45 points

Total: 100 points.
