q# Python DSA Basics Drills

Goal: build automatic fluency with core Python operations used in interviews—lists, dicts, sets, heaps, bisect, counters, deques, slicing, iteration patterns.

## Setup

```bash
# any Python 3.10+
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
python -m pip install -U pip pytest
pytest -q
```

Use `-x --maxfail=1` to stop at the first failure:

```bash
pytest -x --maxfail=1
```

Workflow:
1. Run pytest to see the first failing test.
2. Open `src/basics.py` and implement the required function.
3. Re-run pytest; iterate until green.

Optional: run a focused test, e.g. only heaps/bisect:
```bash
pytest -k "heap or bisect"
```

## Contents

- `src/basics.py` — function stubs to implement.
- `tests/test_iteration.py` — enumerate, indices, values, items.
- `tests/test_structures.py` — sets, dicts, counters, default dicts.
- `tests/test_algos.py` — two-sum, sliding window, binary search, heaps, rotation.
- `tests/test_strings.py` — common string ops.


## To run specific tests

Use pytest “node ids” and `-k` expressions.

Run a single file:

```bash
pytest tests/test_algos.py
```

Run one test function:

```bash
pytest tests/test_algos.py::test_two_sum_indices
```

Run a test method in a class:

```bash
pytest tests/test_algos.py::TestBasics::test_two_sum_indices
```

Run tests whose names match a substring:

```bash
pytest -k "two_sum_indices"
pytest -k "two_sum and not slow"
```

Run by marker:

```bash
pytest -m "slow"
pytest -m "not slow"
```

List node ids to copy-paste:

```bash
pytest --collect-only -q
```

Re-run only last failures:

```bash
pytest -lf
```

Increase detail when running a single test:

```bash
pytest -vv tests/test_algos.py::test_two_sum_indices
```

Parametrized cases: run only one parameter by node id or `-k` filter, e.g.

```bash
pytest -k "test_rotate_right and [k=3]"
```
