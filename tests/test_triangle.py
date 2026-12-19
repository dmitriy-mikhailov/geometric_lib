import unittest
import square
 
 
class SquareTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)
 
    def test_area_integer(self):
        self.assertEqual(square.area(5), 25)
 
    def test_area_float(self):
        self.assertAlmostEqual(square.area(1.5), 2.25)
 
    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)
 
    def test_perimeter_integer(self):
        self.assertEqual(square.perimeter(5), 20)
 
    def test_perimeter_float(self):
        self.assertAlmostEqual(square.perimeter(1.5), 6.0)

if __name__ == "__main__":
    unittest.main()
 