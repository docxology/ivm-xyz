# `tests/`

Run the full suite from the **repository root**. Pytest collects both
`unittest.TestCase` classes and the standalone functions and parametrized cases
in [`test_coverage_gaps.py`](test_coverage_gaps.py).

```bash
uv run --locked --extra dev --extra visualization python -m pytest tests/
```

uv uses the repository's [Python 3.15 development pin](../.python-version).
Add `--python 3.14` to `uv run` to reproduce the same locked suite on Python
3.14.

Omit `--extra visualization` to run without the visualization extra. Tests that
require `matplotlib` skip when it is unavailable.

Use the following command for the `unittest.TestCase` subset. Both collectors
import the coverage-gap module, so discovery still needs the `dev` extra.

```bash
uv run --locked --extra dev --extra visualization python -m unittest discover tests
```

The [logging runner](../scripts/test_runner.py) uses the same subset. The
[report generator](../scripts/generate_comprehensive_report.py) also uses
`unittest` and adds documentation checks.

To run an individual `unittest` module without extras:

```bash
uv run python -m unittest tests.test_conversion
```

- **Optional deps**: `tests/_support/optional_deps.py` — visualization tests **skip** if `matplotlib` is missing.
- **Shared data**: `tests/_support/fixtures.py` (e.g. simplex vertices/faces).

See [AGENTS.md](AGENTS.md).
