import unittest
from minimim_substring import minimum_substring

class TestMinimumSubstring(unittest.TestCase):
    def test_minimum_substring(self):
        self.assertEqual(minimum_substring("abcdef", "cab"), "cab")
        self.assertEqual(minimum_substring("keyboard", "boy"), "boy")
        self.assertEqual(minimum_substring("abcdef", "def"), "def")
        self.assertEqual(minimum_substring("abcdef", "abc"), "abc")
        self.assertEqual(minimum_substring("abcdef", "def"), "def")     

if __name__ == "__main__":
    unittest.main(argv=[''], exit=False)    