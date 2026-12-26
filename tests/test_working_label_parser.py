"""Security regression for the archived flextegrity geometry-label parser."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FLEX = ROOT / "working" / "forked_from_SoT" / "flextegrity.py"


def _load_flextegrity():
    archive = str(ROOT / "archive")
    working = str(ROOT / "working" / "forked_from_SoT")
    for path in (working, archive):
        if path not in sys.path:
            sys.path.insert(0, path)
    spec = importlib.util.spec_from_file_location("flextegrity_under_test", FLEX)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_geometry_labels_resolve_without_eval() -> None:
    source = FLEX.read_text(encoding="utf-8")
    assert "eval(" not in source
    module = _load_flextegrity()
    cube = module.Cube()
    assert set(cube.vertexes) == set("abcdefgh")
    assert len(module.Octahedron().vertexes) == 6
    assert len(module.RD().vertexes) == 14


def test_malicious_label_is_rejected_without_execution(tmp_path: Path) -> None:
    module = _load_flextegrity()
    marker = tmp_path / "pwned"
    payload = f"__import__('pathlib').Path({str(marker)!r}).write_text('x')"
    with pytest.raises(ValueError, match="unknown geometry label"):
        module._vector_for_label(payload)
    assert not marker.exists()
