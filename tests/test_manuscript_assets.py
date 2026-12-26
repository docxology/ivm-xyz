"""Manuscript figure and coverage configuration checks."""

from __future__ import annotations

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_manuscript_figure_links_resolve_from_clean_checkout() -> None:
    section = ROOT / "docs" / "manuscript" / "03_results.md"
    text = section.read_text(encoding="utf-8")
    figure = section.parent / "figures" / "ivm-tetrahedron.png"
    assert figure.is_file() and figure.stat().st_size > 0
    assert "](figures/ivm-tetrahedron.png)" in text


def test_pyproject_configures_coverage_floor() -> None:
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert data["tool"]["coverage"]["run"]["source"] == ["ivm_xyz"]
    assert data["tool"]["coverage"]["report"]["fail_under"] >= 95
