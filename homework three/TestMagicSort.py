import unittest
from MagicSort import linear_scan, reverse_list, insertion_sort, quick_sort, merge_sort,  magic_sort

class Test_linear_scan(unittest.TestCase):
    def test_linear_scan_sorted(self):
        self.assertEqual(linear_scan([1, 2, 3, 4, 5]), 1)

    def test_linear_scan_unsorted(self):
        self.assertEqual(linear_scan([3, 1, 4, 2, 5]), 2)

    def test_linear_scan_reverse_sorted(self):
        self.assertEqual(linear_scan([5, 4, 3, 2, 1]), 3)

class Test_reverse_list(unittest.TestCase): 
    def test_reverse_list(self):
        L = [1, 2, 3, 4, 5]
        reverse_list(L)
        self.assertEqual(L, [5, 4, 3, 2, 1])

    def test_duplicate_elements(self):
        L = [1, 2, 2, 3, 3]
        reverse_list(L)
        self.assertEqual(L, [3, 3, 2, 2, 1])

    def test_reverse_list_empty(self):
        L = []
        reverse_list(L)
        self.assertEqual(L, [])

class Test_insertionsort(unittest.TestCase): 
    def test_insertionsort(self):
        L = [5, 2, 4, 1, 3]
        insertion_sort(L, 0, len(L))
        self.assertEqual(L, [1, 2, 3, 4, 5])

    def test_insertionsort_duplicate_elements(self):
        L = [3, 1, 2, 3, 1]
        insertion_sort(L, 0, len(L))
        self.assertEqual(L, [1, 1, 2, 3, 3])

    def test_insertionsort_empty(self):
        L = []
        insertion_sort(L, 0, len(L))
        self.assertEqual(L, [])
    
class Test_mergesort(unittest.TestCase): 
    def test_mergesort(self):
        L = [5, 2, 4, 1, 3]
        merge_sort(L, 0, len(L))
        self.assertEqual(L, [1, 2, 3, 4, 5])

    def test_mergesort_duplicate_elements(self):
        L = [3, 1, 2, 3, 1]
        merge_sort(L, 0, len(L))
        self.assertEqual(L, [1, 1, 2, 3, 3])

    def test_mergesort_empty(self):
        L = []
        merge_sort(L, 0, len(L))
        self.assertEqual(L, [])    

class Test_quicksort(unittest.TestCase): 
    def test_quicksort(self):
        L = [5, 2, 4, 1, 3]
        quick_sort(L, left=0, right=len(L))
        self.assertEqual(L, [1, 2, 3, 4, 5])

    def test_quicksort_duplicate_elements(self):
        L = [3, 1, 2, 3, 1]
        quick_sort(L, left=0, right=len(L))
        self.assertEqual(L, [1, 1, 2, 3, 3])

    def test_quicksort_empty(self):
        L = []
        quick_sort(L, left=0, right=len(L))
        self.assertEqual(L, [])    

class Test_magicsort(unittest.TestCase): 
    def test_magicsort(self):
        L = [5, 2, 4, 1, 3]
        magic_sort(L)
        self.assertEqual(L, [1, 2, 3, 4, 5])

    def test_magicsort_duplicate_elements(self):
        L = [3, 1, 2, 3, 1]
        magic_sort(L)
        self.assertEqual(L, [1, 1, 2, 3, 3])    

    def test_magicsort_empty(self): 
        L = []
        magic_sort(L)
        self.assertEqual(L, [])
    
if __name__ == '__main__':
    unittest.main()