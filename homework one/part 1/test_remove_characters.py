# your tests
import unittest
from remove_characters import remove_characters

class TestRemoveCharacters(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(remove_characters("hello world", "lo"), "he wrd")

    def test_remove_all(self):
        self.assertEqual(remove_characters("aaaaa", "a"), "")

    def test_empty_input_string(self):
        self.assertEqual(remove_characters("", "abc"), "")

if __name__ == "__main__":
    unittest.main()