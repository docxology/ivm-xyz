# Changelog

All notable changes to `ivm-xyz` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the version scheme
declared in `pyproject.toml`.

## [Unreleased]

### Fixed

- Correct triangle areas returned by `Triangle` and `make_tri` (#66).
  XYZ now reports square units using Heron's formula. IVM counts unit-edge
  equilateral triangles. Callers using the old `ivm_area()` for ordinary
  Euclidean area should use `xyz_area()`. Volume conversions are unchanged.

## [2026.12.29] (planned)

### Changed

- Use calendar versions in the form `YYYY.MM.DD`, with an optional same-day revision. Earlier release identifiers remain unchanged.

## [0.2.0] - 2026-12-26

### Added

- Public-repository standard surfaces: `docs/` documentation tree, task guides,
  manuscript configuration alignment, API reference, verification guide,
  citation/release metadata, and repository-local standard check scripts.
- Continuous integration standard-compliance checks alongside the project's own
  test gates.
