"""Release metadata must agree across pyproject, package, citation, and changelog."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import ivm_xyz

ROOT = Path(__file__).resolve().parents[1]


def test_version_is_consistent_across_release_metadata() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    version = project["version"]
    assert ivm_xyz.__version__ == version
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert re.search(rf'^version:\s*"?{re.escape(version)}"?$', citation, re.MULTILINE)
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    headings = re.findall(r"^##\s+\[?([^\]\s]+)\]?", changelog, re.MULTILINE)
    released = [heading for heading in headings if heading.lower() != "unreleased"]
    assert released[0] == version


def test_reuse_metadata_and_license_text_match_project() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    reuse = tomllib.loads((ROOT / "REUSE.toml").read_text(encoding="utf-8"))
    assert reuse["SPDX-PackageName"] == project["name"]
    assert reuse["SPDX-PackageVersion"] == project["version"]
    assert reuse["SPDX-PackageDownloadLocation"] == "https://github.com/docxology/ivm-xyz"
    assert (ROOT / "LICENSES" / "MIT.txt").read_text(encoding="utf-8") == (
        ROOT / "LICENSE"
    ).read_text(encoding="utf-8")


def test_api_reference_check_works_in_a_renamed_checkout(tmp_path: Path) -> None:
    checkout = tmp_path / "ivm-xyz"
    package = checkout / "ivm_xyz"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text('"""An example module."""\n', encoding="utf-8")
    shutil.copyfile(ROOT / "pyproject.toml", checkout / "pyproject.toml")
    command = [sys.executable, str(ROOT / "scripts" / "build_api_docs.py")]

    subprocess.run([*command, "--root", str(checkout), "--write"], check=True)
    renamed = tmp_path / "geometry-review"
    shutil.copytree(checkout, renamed)
    result = subprocess.run(
        [*command, "--root", str(renamed), "--check"],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    index = renamed / "docs" / "api" / "index.md"
    assert index.read_text(encoding="utf-8").splitlines()[0] == "# API Reference — `ivm-xyz`"
