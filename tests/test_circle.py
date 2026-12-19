import math
import unittest
import circle
 
 
class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)
 
    def test_area_unit_radius(self):
        self.assertAlmostEqual(circle.area(1), math.pi)
 
    def test_area_integer_radius(self):
        self.assertAlmostEqual(circle.area(5), 25 * math.pi)
 
    def test_area_float_radius(self):
        self.assertAlmostEqual(circle.area(2.5), 6.25 * math.pi)
 
    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)
 
    def test_perimeter_unit_radius(self):
        self.assertAlmostEqual(circle.perimeter(1), 2 * math.pi)
 
    def test_perimeter_integer_radius(self):
        self.assertAlmostEqual(circle.perimeter(5), 10 * math.pi)
 
    def test_perimeter_float_radius(self):
        self.assertAlmostEqual(circle.perimeter(2.5), 5 * math.pi)

if __name__ == "__main__":
    unittest.main()
 