# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Security

- Resolved all open Dependabot alerts by upgrading vulnerable (transitive/dev)
  dependencies: `pillow` → 12.3.0, `black` → 26.x, `pytest` → 9.x,
  `fonttools` → 4.63.0.
- Upgraded `pillow` (transitive via matplotlib/imageio) to **13.0.0**, resolving
  Dependabot alert #23 / GHSA-8g5g-8vmr-9782 (CVE-2026-112403, critical heap
  buffer overflow in `ImagingJpegDecode`). No `pillow <= 12.3.0` remains in
  `uv.lock`. An explicit `pillow>=13.0.0` floor now guards the `visualization`
  extra for non-locked installs.

### Changed

- **Dropped support for Python 3.8 and 3.9** (both end-of-life). The minimum
  supported version is now **Python 3.10**. This was required so the dependency
  resolver could select the patched releases above.
- **Dropped support for Python 3.10** (end-of-life 2026-10-31). The minimum
  supported version is now **Python 3.11**. Required because the patched Pillow
  13.0.0 release does not support Python 3.10, and keeping a 3.10 resolution
  marker would have left the vulnerable pillow in `uv.lock`.

### Added

- Full type hints across the package; `mypy` runs clean and the shipped
  `py.typed` marker is now meaningful.
- GitHub Actions CI: test matrix on Python 3.11/3.12/3.13 with a 95% coverage
  floor, plus a lint/typecheck job (`black`, `flake8`, `mypy`).
- Dependabot configuration for weekly `uv` and `github-actions` updates.
- Pre-commit configuration (`black`, `flake8`, `mypy`, hygiene hooks).
- `tests/test_coverage_gaps.py`, raising line coverage from ~93% to ~99%.
- CI hardening: workflow-level least-privilege `permissions`, third-party
  actions pinned to commit SHAs, a `uv lock --check` freshness gate, and a
  `pip-audit` dependency-audit job.
- New `dependency-review` (PR dependency scanning) and `CodeQL` (static
  security analysis) workflows.
- Dependabot now uses the native `uv` ecosystem for `uv.lock`/`pyproject`
  updates instead of the legacy `pip` ecosystem.

### Fixed

- Documentation now matches the code: `vector_to_qvector` / `qvector_to_vector`
  examples import from `ivm_xyz.conversion.converters` (the package `__init__`
  exports `xyz_to_ivm` / `ivm_to_xyz` only), the coordinate tuples are named
  `XYZ` / `IVM` (not `xyz_vector` / `ivm_vector`), `Svector` is described as
  wrapping an XYZ triple, and the `.github/` notes list all three workflows.
- Stale counts and claims replaced with the dated snapshot convention
  (112 collected / 111 passed / 1 skipped): per-file test counts, "Edge Counting
  Functions: 10", "Vector class: 19 methods", `working/` tracking status, and
  the CI test matrix in the `[Unreleased]` notes (3.11/3.12/3.13).
- `references` links to the Euler volume write-up now use `https://` and the
  one dead in-tree anchor (`docs/AGENTS.md#visualization-module`) is repaired.
- `uv.lock` refreshed to current compatible patch/minor releases
  (`numpy` 2.5.4, `matplotlib` 3.11.2, `mypy` 2.4.0, `flake8` 7.4.1,
  `coverage` 7.17.0, `fonttools` 4.67.0, `imageio` 2.38.1, …).
- CI dependency installation now uses `uv sync --locked`, so every job tests
  the committed lockfile.
- `PolyhedronPlotter.animate_polyhedron` now streams frames directly to the
  GIF writer instead of buffering all 180 frames per worker, bounding peak
  memory by the active frame buffers. Calling it with no registered polyhedra
  is now a no-op instead of raising an executor error.
- `Vector.rotaxis` now rejects a zero-length rotation axis with a clear
  `ValueError` instead of silently rotating about the Z-axis.
- `Tetrahedron.ivm_volume` now treats a numerically negative radicand within
  `1e-12` relative tolerance as the degenerate zero-volume case, so thin and
  coplanar valid tetrahedra no longer raise while impossible edge sets still do.
- `Triangle` now validates finite positive edge lengths and the triangle
  inequality at construction, raising `ValueError` instead of producing bogus
  positive areas or raw `math.sqrt` errors. Degenerate `a + b == c` edges
  produce zero area.
- `PolyhedronPlotter.animate_polyhedron` no longer crashes on matplotlib ≥ 3.10:
  the removed `FigureCanvas.tostring_rgb` API is replaced with `buffer_rgba`.
- Worker-thread exceptions in `animate_polyhedron` are now surfaced instead of
  being silently swallowed by an unconsumed `executor.map`.
- Replaced imageio's deprecated `fps=` argument with `duration=`.
- `ivm_xyz/py.typed` is now actually shipped: it was declared in
  `[tool.setuptools.package-data]` but missing from the package directory.
- `[tool.setuptools] packages` now includes the four subpackages, so wheels
  install `ivm_xyz.core`, `ivm_xyz.conversion`, `ivm_xyz.polyhedra` and
  `ivm_xyz.visualization` (previously only the top-level package was listed).
- `scripts/generate_comprehensive_report.py` no longer runs subprocesses
  through the shell (`shell=True` removed; commands are argv lists).

### Removed

- Stale `working/setup.py`: a v0.1.0 packaging shim duplicating metadata that
  `pyproject.toml` already owns (the root copy was removed earlier); the tracked
  `working/forked_from_SoT/` reference forks are unaffected.
- Dead/broken `suppress` branch in `Polyhedron.translate` (it referenced a
  `_suppress` method that exists nowhere and would raise if reached).
- Redundant `setup.py`: `pyproject.toml` is the single source of packaging
  truth; CI black scope and docs updated accordingly.

## [0.2.0]

- Baseline release: XYZ ↔ IVM conversion, tetrahedron/triangle volume and area,
  polyhedra (Concentric Hierarchy), edge counting, and matplotlib visualization.
