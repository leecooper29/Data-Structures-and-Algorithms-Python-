import unittest
from find_reverse import find_reverse

class TestFindReverse(unittest.TestCase):
    def test_find_reverse(self):
        self.assertEqual(
            find_reverse(["hello", "world", "python"]),
            {"hello": ["o", "l", "l", "e", "h"],"world": ["d", "l", "r", "o", "w"],"python": ["n", "o", "h", "t", "y", "p"],},
        )

    def test_find_reverse_empty(self):
        self.assertEqual(find_reverse([]), {})

    def test_find_reverse_one_word(self):
        self.assertEqual(find_reverse(["hello"]), {"hello": ["o", "l", "l", "e", "h"]})

    def test_find_reverse_two_words(self):
        self.assertEqual(
            find_reverse(["hello", "world"]),{"hello": ["o", "l", "l", "e", "h"],"world": ["d", "l", "r", "o", "w"]},
        )

if __name__ == "__main__":
    unittest.main()
