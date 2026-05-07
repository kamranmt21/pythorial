import unittest
import jalase_39

class TestFunctions(unittest.TestCase):
    def test_positive_numbers(self):
        result = jalase_39.summurize_numbers(1,2,3,4,5)
        self.assertEqual(result, 15)
    
    def test_negative_numbers(self):
        result = jalase_39.summurize_numbers(-1,-2,-3,-4,-5)
        self.assertEqual(result, -15)
    
    def test_positive_and_negative_numbers(self):
        result = jalase_39.summurize_numbers(1,2,3,4,5,-1,-2,-3,-4,-5)
        self.assertEqual(result, 0)


if __name__ == '__main__':
    unittest.main()

