import unittest
from square import area, perimeter


class SquareTestCase(unittest.TestCase):

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_area_one(self):
        self.assertEqual(area(1), 1)

    def test_area_five(self):
        self.assertEqual(area(5), 25)

    def test_area_float(self):
        self.assertEqual(area(4.5), 20.25)

    def test_perimeter_zero(self):
        self.assertEqual(perimeter(0), 0)

    def test_perimeter_one(self):
        self.assertEqual(perimeter(1), 4)

    def test_perimeter_five(self):
        self.assertEqual(perimeter(5), 20)

    def test_perimeter_float(self):
        self.assertEqual(perimeter(3.5), 14.0)


if __name__ == "__main__":
    unittest.main()