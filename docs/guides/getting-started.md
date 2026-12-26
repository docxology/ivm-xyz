# Getting started

Python computational geometry package converting between Cartesian XYZ and IVM quadray coordinates, with vector operations, tetrahedron and triangle measurements, regular polyhedra, and optional Matplotlib visualizations.

## Setup

```bash
uv sync --locked --extra dev --extra visualization
```

## First checks

```bash
MPLBACKEND=Agg uv run pytest tests/ -v --cov=ivm_xyz --cov-report=term-missing --cov-fail-under=95
```

Read [../verification.md](../verification.md) for every gate and what it proves, [../repository-standard.md](../repository-standard.md) for the repository contract, and the [documentation index](../documentation-index.md) for all documents.
