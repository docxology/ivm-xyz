"""
Two position vectors (from origin) -> make_tri -> IVM and XYZ triangle areas.

``make_tri`` uses Heron's formula on ``|v0|``, ``|v1|`` and ``|v1-v0|``.
With ``--check``, compare both area units independently using half the
magnitude of the Cartesian cross product.

Run from repo root:
  uv run python examples/orchestrators/orch_triangle_make_tri.py
  uv run python examples/orchestrators/orch_triangle_make_tri.py --check
"""

from __future__ import annotations

import argparse
import math
import sys
from typing import List, Optional, Tuple

from ivm_xyz import Vector, make_tri

DEFAULT_RTOl = 1e-9
DEFAULT_ATOL = 1e-12


def _reference_areas(v1: Vector, v2: Vector) -> Tuple[float, float]:
    xyz_area = v1.cross(v2).length() / 2
    return 4 * xyz_area / math.sqrt(3), xyz_area


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if make_tri disagrees with the cross-product area in either unit",
    )
    p.add_argument("--rtol", type=float, default=DEFAULT_RTOl)
    p.add_argument("--atol", type=float, default=DEFAULT_ATOL)
    args = p.parse_args(argv)

    print("=== make_tri: canonical basis in XY ===")
    v1 = Vector((1.0, 0.0, 0.0))
    v2 = Vector((0.0, 1.0, 0.0))
    ivm_a, xyz_a = make_tri(v1, v2)
    ref_ivm, ref_xyz = _reference_areas(v1, v2)
    print(f"  IVM area: {ivm_a:.6f}  (cross product: {ref_ivm:.6f})")
    print(f"  XYZ area: {xyz_a:.6f}  (cross product: {ref_xyz:.6f})")
    if args.check:
        if not math.isclose(ivm_a, ref_ivm, rel_tol=args.rtol, abs_tol=args.atol):
            print("  FAIL: IVM vs cross product", file=sys.stderr)
            return 1
        if not math.isclose(xyz_a, ref_xyz, rel_tol=args.rtol, abs_tol=args.atol):
            print("  FAIL: XYZ vs cross product", file=sys.stderr)
            return 1

    print("\n=== make_tri: scaled legs (3 and 4 in XY, edge 5) ===")
    v1 = Vector((3.0, 0.0, 0.0))
    v2 = Vector((0.0, 4.0, 0.0))
    ivm_a, xyz_a = make_tri(v1, v2)
    ref_ivm, ref_xyz = _reference_areas(v1, v2)
    print(f"  IVM area: {ivm_a:.6f}  (cross product: {ref_ivm:.6f})")
    print(f"  XYZ area: {xyz_a:.6f}  (cross product: {ref_xyz:.6f})")
    if args.check:
        if not math.isclose(ivm_a, ref_ivm, rel_tol=args.rtol, abs_tol=args.atol):
            print("  FAIL: IVM vs cross product", file=sys.stderr)
            return 1
        if not math.isclose(xyz_a, ref_xyz, rel_tol=args.rtol, abs_tol=args.atol):
            print("  FAIL: XYZ vs cross product", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
