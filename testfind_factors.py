import unittest
from find_factors import find_factors

class TestFindFactors(unittest.TestCase):
    def test_find_factors(self):
        self.assertEqual(find_factors([2, 3, 4, 5, 6, 7, 8, 9, 10]), {2: [2], 3: [3], 4: [2, 4], 5: [5], 6: [2, 3, 6], 7: [7], 8: [2, 4, 8], 9: [3, 9], 10: [2, 5, 10]})    


    def test_find_factors_empty(self):
        self.assertEqual(find_factors([]), {})

    def test_find_factors_negative(self):
        self.assertEqual(find_factors([-2, 3, 4, 5, 6, 7, 8, 9, 10]), {2: [2], 3: [3], 4: [2, 4], 5: [5], 6: [2, 3, 6], 7: [7], 8: [2, 4, 8], 9: [3, 9], 10: [2, 5, 10]})

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)
