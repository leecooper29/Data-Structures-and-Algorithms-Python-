# your tests
import unittest
from contains_permutation import contains_permutation

class TestContainsPermutation(unittest.TestCase):
    def test_permutation_exists(self):
        self.assertTrue(contains_permutation("oidbcaf", "abc"))

    def test_pattern_longer_than_input(self):
        self.assertFalse(contains_permutation("xyz", "abcd"))

    def test_empty_pattern(self):
        self.assertTrue(contains_permutation("anything", ""))

    def test_repeated_chars(self):
        self.assertFalse(contains_permutation("cbaebabacd", "abbc"))

if __name__ == "__main__":
    unittest.main()