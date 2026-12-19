import unittest
import triangle
 
 
class TriangleTestCase(unittest.TestCase):
    def test_area_zero_height(self):
        self.assertEqual(triangle.area(6, 0), 0)
 
    def test_area_integer(self):
        self.assertEqual(triangle.area(6, 4), 12)
 
    def test_area_odd_result(self):
        self.assertEqual(triangle.area(3, 3), 4.5)
 
    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(2.5, 4), 5.0)
 
    def test_perimeter_pythagorean(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)
 
    def test_perimeter_equilateral(self):
        self.assertEqual(triangle.perimeter(7, 7, 7), 21)
 
    def test_perimeter_float(self):
        self.assertAlmostEqual(triangle.perimeter(1.5, 2.5, 3.0), 7.0)
 
    def test_perimeter_zero(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

if __name__ == "__main__":
    unittest.main()
 