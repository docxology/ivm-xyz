# Testing

The test suite is part of the tracked source and should run offline with real files or deterministic fixtures.

```bash
uv sync --locked --extra dev --extra visualization
MPLBACKEND=Agg uv run pytest tests/ -v --cov=ivm_xyz --cov-report=term-missing --cov-fail-under=95
```

## Related gates

```bash
uv lock --check
uv run black --check ivm_xyz/ tests/ scripts/ examples/ && uv run flake8 ivm_xyz/ tests/ scripts/ examples/ && uv run mypy
uv run python scripts/verify_documentation.py
```

See [../verification.md](../verification.md) for expected scope and
[../manuscript/README.md](../manuscript/README.md) for manuscript checks.
