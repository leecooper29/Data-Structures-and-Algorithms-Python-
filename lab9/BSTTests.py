import unittest
from BST import BinarySearchTree

class TestBinarySearchTree(unittest.TestCase):
    def setUp(self):
        self.BST = BinarySearchTree()
        self.data = [12, 4, 20, 8, 1, 16, 27]
        for d in self.data:
            self.BST.insert(d)

    def test_get_max(self):
        self.assertEqual(self.BST.get_max(), 27)

    def test_get_min(self):
        self.assertEqual(self.BST.get_min(), 1)

    def test_in_order(self):
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t, [1, 4, 8, 12, 16, 20, 27])

    def test_pre_order(self):
        t = []
        self.BST.traverse_pre_order(self.BST.root, t)
        self.assertEqual(t, [12, 4, 1, 8, 20, 16, 27])

    def test_post_order(self):
        t = []
        self.BST.traverse_post_order(self.BST.root, t)
        self.assertEqual(t, [1, 8, 4, 16, 27, 20, 12])

    def test_delete_leaf(self):
        self.BST.delete(1)
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t, [4, 8, 12, 16, 20, 27])

    def test_delete_node_one_child(self):
        self.BST.insert(17)
        self.BST.delete(16)
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t, [1, 4, 8, 12, 17, 20, 27])

    def test_delete_root_two_children(self):
        self.BST.delete(12)
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t, [1, 4, 8, 16, 20, 27])

    def test_delete_root_single_child(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.insert(5)
        bst.delete(5)
        self.assertEqual(bst.root.data, 10)

    def test_delete_nonexistent_key(self):
        self.BST.delete(999)
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t, [1, 4, 8, 12, 16, 20, 27])

    def test_insert_negative_numbers(self):
        self.BST.insert(-10)
        self.assertEqual(self.BST.get_min(), -10)

    def test_insert_duplicate(self):
        self.BST.insert(12)
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t.count(12), 1)

    def test_delete_all_items(self):
        for x in self.data:
            self.BST.delete(x)
        self.assertIsNone(self.BST.root)

    def test_delete_left_child(self):
        self.BST.delete(4)
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t, [1, 8, 12, 16, 20, 27])

    def test_delete_right_child(self):
        self.BST.delete(20)
        t = []
        self.BST.traverse_in_order(self.BST.root, t)
        self.assertEqual(t, [1, 4, 8, 12, 16, 27])

    def test_insert_into_empty_tree(self):
        bst = BinarySearchTree()
        bst.insert(50)
        self.assertEqual(bst.root.data, 50)

    def test_delete_only_element(self):
        bst = BinarySearchTree()
        bst.insert(10)
        bst.delete(10)
        self.assertIsNone(bst.root)

    def test_min_after_deletion(self):
        self.BST.delete(1)
        self.assertEqual(self.BST.get_min(), 4)

    def test_max_after_deletion(self):
        self.BST.delete(27)
        self.assertEqual(self.BST.get_max(), 20)

    def test_multiple_inserts(self):
        bst = BinarySearchTree()
        vals = [5, 3, 7, 2, 4, 6, 8]
        for v in vals:
            bst.insert(v)
        t = []
        bst.traverse_in_order(bst.root, t)
        self.assertEqual(t, [2, 3, 4, 5, 6, 7, 8])

if __name__ == "__main__":
    unittest.main()
