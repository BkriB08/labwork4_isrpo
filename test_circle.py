import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):

    def test_area_zero(self):
        self.assertAlmostEqual(area(0), 0)

    def test_area_one(self):
        self.assertAlmostEqual(area(1), math.pi)

    def test_area_six(self):
        self.assertAlmostEqual(area(6), 36 * math.pi)

    def test_area_float(self):
        self.assertAlmostEqual(area(7.5), 56.25 * math.pi)

    def test_perimeter_zero(self):
        self.assertAlmostEqual(perimeter(0), 0)

    def test_perimeter_one(self):
        self.assertAlmostEqual(perimeter(1), 2 * math.pi)

    def test_perimeter_four(self):
        self.assertAlmostEqual(perimeter(4), 8 * math.pi)

    def test_perimeter_float(self):
        self.assertAlmostEqual(perimeter(4.5), 9 * math.pi)


if __name__ == "__main__":
    unittest.main()