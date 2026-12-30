"""
Triangle class for calculating areas in IVM and XYZ coordinate systems.
"""

from __future__ import annotations

from math import isfinite, sqrt
from typing import TYPE_CHECKING, Tuple

from ivm_xyz.core.constants import ROOT3

if TYPE_CHECKING:
    from ivm_xyz.core.vectors import Vector

# A unit-edge equilateral triangle has height sqrt(3)/2 in Cartesian units.
_UNIT_TRIANGLE_AREA = ROOT3 / 4

# Relative tolerance for the floating-point triangle-inequality check so that
# collinear inputs computed through vector lengths are accepted as degenerate.
TRIANGLE_RELATIVE_TOLERANCE = 1e-12


class Triangle:
    """
    Represents a triangle, facilitating the calculation of areas
    in both IVM and XYZ coordinate systems.

    Edges use a shared length unit. XYZ measures area in unit squares
    and IVM measures area in equilateral triangles of unit edge.

    Attributes:
        a, b, c: Edge lengths of the triangle
    """

    def __init__(self, a: float, b: float, c: float) -> None:
        """
        Initialize triangle with three edge lengths.

        Args:
            a: First edge length
            b: Second edge length
            c: Third edge length

        Raises:
            ValueError: If any edge is not finite and positive, or if the
                edges violate the triangle inequality.
        """
        edges = (a, b, c)
        if not all(isfinite(edge) and edge > 0 for edge in edges):
            raise ValueError("Triangle edge lengths must be finite positive numbers")
        longest = max(edges)
        if longest > (a + b + c - longest) * (1 + TRIANGLE_RELATIVE_TOLERANCE):
            raise ValueError("Triangle edge lengths violate the triangle inequality")
        self.a = a
        self.b = b
        self.c = c

    def ivm_area(self) -> float:
        """
        Calculate area using the IVM system.

        Divide the square-unit area by the area of one unit-edge
        equilateral triangle. Degenerate triangles return ``0.0``.

        Returns:
            float: Area in IVM units
        """
        return self.xyz_area() / _UNIT_TRIANGLE_AREA

    def xyz_area(self) -> float:
        """
        Calculate area using the XYZ system.

        Heron's formula gives the area directly in squared edge units.

        Returns:
            float: Area in unit squares, or zero for a degenerate triangle.
        """
        s = (self.a + self.b + self.c) / 2
        product = s * (s - self.a) * (s - self.b) * (s - self.c)
        return sqrt(max(product, 0.0))


def make_tri(v0: Vector, v1: Vector) -> Tuple[float, float]:
    """
    Generate a triangle from two vectors and calculate its areas.

    Args:
        v0: First vector (must have length() method)
        v1: Second vector (must have length() method)

    Returns:
        tuple: (ivm_area, xyz_area) in unit equilateral triangles and unit squares.
    """
    tri = Triangle(v0.length(), v1.length(), (v1 - v0).length())
    return tri.ivm_area(), tri.xyz_area()
