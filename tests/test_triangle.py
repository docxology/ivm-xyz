"""
Tests for Triangle class.
"""

import unittest
from math import sqrt
from ivm_xyz.core.triangle import Triangle, make_tri
from ivm_xyz.core.vectors import Qvector, Vector
from ivm_xyz.core.constants import D


class TestTriangle(unittest.TestCase):
    """Test cases for Triangle class."""

    def test_equilateral_triangle(self):
        """Test equilateral triangle area calculation."""
        tri = Triangle(D, D, D)
        self.assertAlmostEqual(tri.ivm_area(), 1.0)
        self.assertAlmostEqual(tri.xyz_area(), sqrt(3) / 4)

    def test_triangle_area_scales_with_squared_edge_length(self):
        """The altitude of a 5-5-6 triangle is 4."""
        for scale in (0.5, 1.0, 2.0):
            with self.subTest(scale=scale):
                tri = Triangle(5 * scale, 5 * scale, 6 * scale)
                self.assertAlmostEqual(tri.xyz_area(), 12 * scale**2)
                self.assertAlmostEqual(tri.ivm_area(), 16 * sqrt(3) * scale**2)

    def test_make_tri_from_vectors(self):
        """Check Heron's area independently against a 3D cross product."""
        v0 = Vector((1, 2, 3))
        v1 = Vector((2, 0, 1))
        ivm_area, xyz_area = make_tri(v0, v1)
        self.assertAlmostEqual(xyz_area, v0.cross(v1).length() / 2)
        self.assertAlmostEqual(ivm_area, 2 * sqrt(15))

    def test_make_tri_from_quadray_edges(self):
        """Edges between three quadray basis endpoints span one IVM face."""
        a = Qvector((1, 0, 0, 0))
        b = Qvector((0, 1, 0, 0))
        c = Qvector((0, 0, 1, 0))
        ivm_area, xyz_area = make_tri((b - a).xyz(), (c - a).xyz())
        self.assertAlmostEqual(ivm_area, 1.0)
        self.assertAlmostEqual(xyz_area, sqrt(3) / 4)

    def test_triangle_herons_formula(self):
        """A 3-4-5 right triangle covers half a 3 by 4 rectangle."""
        tri = Triangle(3, 4, 5)
        self.assertAlmostEqual(tri.xyz_area(), 6.0)
        self.assertAlmostEqual(tri.ivm_area(), 8 * sqrt(3))

    def test_non_positive_and_non_finite_edges_rejected(self):
        """Triangle edge lengths must be finite positive numbers."""
        invalid = [
            (-1, 1, 1),
            (0, 1, 1),
            (1, -1, -1),
            (float("nan"), 1, 1),
            (float("inf"), 1, 1),
        ]
        for edges in invalid:
            with self.subTest(edges=edges):
                with self.assertRaises(ValueError):
                    Triangle(*edges)

    def test_impossible_triangle_rejected(self):
        """Edges violating the triangle inequality must raise clearly."""
        with self.assertRaises(ValueError):
            Triangle(1, 1, 10)

    def test_degenerate_triangle_has_zero_area(self):
        """Collinear edge lengths are allowed and produce zero area."""
        tri = Triangle(1, 1, 2)
        self.assertEqual(tri.ivm_area(), 0.0)
        self.assertEqual(tri.xyz_area(), 0.0)


if __name__ == "__main__":
    unittest.main()
