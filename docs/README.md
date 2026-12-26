# `docs/`

Project documentation: API, modules, background, structure, and agent-oriented workflows. Package public API and version live in the repository root [pyproject.toml](../pyproject.toml) and [ivm_xyz/__init__.py](../ivm_xyz/__init__.py).

**Start here:** [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) (topic index and reading paths).

| File | Description |
|------|-------------|
| [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) | Topic / use-case index; maintenance checklist |
| [AGENTS.md](AGENTS.md) | Full agent / developer guide (workflows, paths, `uv`, outputs) |
| [API index](api/README.md) | Exported names, module boundaries, and the geometry replay |
| [API.md](API.md) | Class and function reference (signatures) |
| [MODULES.md](MODULES.md) | Per-module narrative and `AGENTS` links by subfolder |
| [STRUCTURE.md](STRUCTURE.md) | Tree layout and import examples |
| [TESTING_SUMMARY.md](TESTING_SUMMARY.md) | How to run tests; `outputs/` log/report names |
| [BACKGROUND.md](BACKGROUND.md) | IVM, Synergetics, and volume/area at a high level |
| [TECHNICAL_REFERENCE.md](TECHNICAL_REFERENCE.md) | Algorithms, precision, and implementation notes |
| [.cursorrules](.cursorrules) | House style for contributors and tools (if present) |
| [Manuscript](manuscript/README.md) | Canonical paper and bounded verification workflow |

**Reading order (typical):** [package guide](package-guide.md) → this index or [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) → [MODULES.md](MODULES.md) or [API.md](API.md) as needed; [BACKGROUND.md](BACKGROUND.md) when the math (IVM vs XYZ, `S3`) needs context.

**Generated (do not hand-edit):** [scripts/generate_comprehensive_report.py](../scripts/generate_comprehensive_report.py) writes outputs/reports/COMPREHENSIVE_TEST_REPORT.md (generated, gitignored) (ignored except the [outputs README](../outputs/README.md)). [scripts/test_runner.py](../scripts/test_runner.py) writes outputs/logs/test_results.log (generated, gitignored) and outputs/reports/test_report.txt (generated, gitignored).

**Examples and orchestrators:** [../examples/AGENTS.md](../examples/AGENTS.md), [../examples/orchestrators/README.md](../examples/orchestrators/README.md); optional env [IVM_XYZ_OUTPUT_ROOT](AGENTS.md) (see [examples/orchestrators/config.py](../examples/orchestrators/config.py)).

The [repository README](../README.md) links to the package guide for the narrative quick start. See [AGENTS.md](AGENTS.md) for the same map with workflow commands.

## Repository-standard documentation

- [Documentation index](documentation-index.md) — complete index of documents under `docs/`.
- [Repository standard](repository-standard.md) — the docxology public-repository standard followed here.
- [Verification](verification.md) — exact reproducible verification commands and what they prove.
- Guides: [getting started](guides/getting-started.md), [testing](guides/testing.md), [manuscript rendering](guides/manuscript-rendering.md), [versioning and releases](guides/versioning-and-releases.md).
- [Manuscript](manuscript/README.md) · [API reference](api/README.md) · [Release notes v0.2.0](releases/v0.2.0.md)
