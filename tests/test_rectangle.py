import unittest
import rectangle
 
 
class RectangleTestCase(unittest.TestCase):
    def test_area_zero_mul(self):
        self.assertEqual(rectangle.area(10, 0), 0)
 
    def test_area_square_mul(self):
        self.assertEqual(rectangle.area(10, 10), 100)
 
    def test_area_different_sides(self):
        self.assertEqual(rectangle.area(4, 6), 24)
 
    def test_area_float_sides(self):
        self.assertAlmostEqual(rectangle.area(1.5, 2), 3.0)
 
    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)
 
    def test_perimeter_different_sides(self):
        self.assertEqual(rectangle.perimeter(4, 6), 20)
 
    def test_perimeter_equal_sides(self):
        self.assertEqual(rectangle.perimeter(5, 5), 20)
 
    def test_perimeter_float_sides(self):
        self.assertAlmostEqual(rectangle.perimeter(1.5, 2.5), 8.0)

if __name__ == "__main__":
    unittest.main()
 