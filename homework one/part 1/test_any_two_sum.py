import unittest
from any_two_sum import any_two_sum

class TestAnyTwoSum(unittest.TestCase):

    def test_any_two_sum(self):
    # Test cases to validate the any_two_sum function
        self.assertTrue(any_two_sum([1, 3, 4, 5], 7))

        self.assertTrue(any_two_sum([10, 15, 3, 7], 17))

        self.assertFalse(any_two_sum([1, 2, 3, 4], 8))

        self.assertFalse(any_two_sum([1,3,4,5],2))
        
        # asserting false when there are no numbers provided 
        self.assertFalse(any_two_sum([], 0))

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)
