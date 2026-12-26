# IVM-XYZ API index

Use the [API reference](../API.md) for signatures and the
[module guide](../MODULES.md) for implementation details.

| Import path | Exported names |
| --- | --- |
| [`ivm_xyz`](../../ivm_xyz/__init__.py) | `Vector`, `Qvector`, `Tetrahedron`, `make_tet`, `Triangle`, `make_tri`, `xyz_to_ivm`, `ivm_to_xyz`, `__version__` |
| [`ivm_xyz.core`](../../ivm_xyz/core/__init__.py) | `Vector`, `Qvector`, `Tetrahedron`, `make_tet`, `Triangle`, `make_tri` |
| [`ivm_xyz.conversion`](../../ivm_xyz/conversion/__init__.py) | `xyz_to_ivm`, `ivm_to_xyz` |
| [`ivm_xyz.polyhedra`](../../ivm_xyz/polyhedra/__init__.py) | `Polyhedron`, `Edge`, `PolyTetrahedron`, `Cube`, `Octahedron`, `Icosahedron`, `Cuboctahedron`, `tet_edges`, `half_oct_edges`, `oct_edges`, `cubocta_edges`, `cubocta_layer` |
| [`ivm_xyz.visualization`](../../ivm_xyz/visualization/__init__.py) | `DEFAULT_PLOT_OUTPUT_DIR`, `PolyhedronPlotter`. Install the `visualization` extra before importing this module. |

`xyz_to_ivm` returns four coefficients with a minimum of zero. Adding the
same value to all four coefficients leaves the Cartesian projection
unchanged. See the [geometry manuscript](../manuscript/README.md) for the
ten replayed coordinate cases and the regular tetrahedron measurements.

The [geometry replay](../reproduce_geometry.py) generates the numerical
receipt at `output/data/ivm-coordinate-evidence.json`. It also stages the
tetrahedron plot and its registry under `output/figures/` before Template
renders the manuscript.

- [Generated API index](index.md)
