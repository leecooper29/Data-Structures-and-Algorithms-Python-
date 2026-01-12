import unittest, random
from MyBSTMap import MyBSTMap

class TestMyBSTMap(unittest.TestCase):
    def test_equal_empty(self):
        """Test that two empty BST maps are equal"""
        bst1 = MyBSTMap()
        bst2 = MyBSTMap()
        self.assertEqual(bst1, bst2)
    
    def test_equal_multiplenodes(self):
        """Test that two BST maps with same structure and key-value pairs are equal"""
        bst1 = MyBSTMap()
        bst2 = MyBSTMap()
        
        # Insert same keys in same order to get identical structure
        keys = [5, 3, 7, 2, 4, 6, 8]
        for key in keys:
            bst1.put(key, f"value_{key}")
            bst2.put(key, f"value_{key}")
        
        self.assertEqual(bst1, bst2)
        
        # Test with single node
        bst3 = MyBSTMap()
        bst4 = MyBSTMap()
        bst3.put(10, "ten")
        bst4.put(10, "ten")
        self.assertEqual(bst3, bst4)

    def test_notequal_multiplenodes_difshapes(self):
        """Test that two BST maps with same keys but different shapes are not equal"""
        bst1 = MyBSTMap()
        bst2 = MyBSTMap()
        
        # Insert same keys in different order to get different structures
        # bst1: balanced structure
        bst1.put(5, "five")
        bst1.put(3, "three")
        bst1.put(7, "seven")
        bst1.put(2, "two")
        bst1.put(4, "four")
        
        # bst2: skewed structure
        bst2.put(2, "two")
        bst2.put(3, "three")
        bst2.put(4, "four")
        bst2.put(5, "five")
        bst2.put(7, "seven")
        
        self.assertNotEqual(bst1, bst2)
        
        # Test with one empty, one non-empty
        bst3 = MyBSTMap()
        bst4 = MyBSTMap()
        bst4.put(1, "one")
        self.assertNotEqual(bst3, bst4)
    
    def test_notequal_multiplenodes_difkvs(self):
        """Test that two BST maps with same structure but different key-value pairs are not equal"""
        bst1 = MyBSTMap()
        bst2 = MyBSTMap()
        
        # Same structure, different keys
        keys1 = [5, 3, 7, 2, 4]
        keys2 = [5, 3, 7, 2, 9]  # Different last key
        
        for key in keys1:
            bst1.put(key, f"value_{key}")
        for key in keys2:
            bst2.put(key, f"value_{key}")
        
        self.assertNotEqual(bst1, bst2)
        
        # Same structure and keys, different values
        bst3 = MyBSTMap()
        bst4 = MyBSTMap()
        
        keys = [5, 3, 7]
        for key in keys:
            bst3.put(key, f"value_{key}")
            bst4.put(key, f"different_{key}")  # Different values
        
        self.assertNotEqual(bst3, bst4)
        
        # Test comparison with non-BSTMap object
        bst5 = MyBSTMap()
        bst5.put(1, "one")
        self.assertNotEqual(bst5, "not a BST")
        self.assertNotEqual(bst5, None)
        self.assertNotEqual(bst5, 42)

unittest.main()