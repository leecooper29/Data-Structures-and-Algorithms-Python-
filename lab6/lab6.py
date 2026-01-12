class OrderedList:
    def __init__(self, items=None):
        """Initialize an ordered list. If `items` is specified, the OrderedList starts with the items in that collection"""
        self._L = sorted(list(items)) if items is not None else list()
            
    def add(self, item):
        """adds item to the list"""
        self._L.append(item)
        self._L.sort()

    def remove(self, item):
        """removes the first occurrence of item from the list. Raise a RuntimeError if the item is not present."""
        if not item in self: raise RuntimeError(f"{item} not in OrderedList")

        self._L.remove(item) # O(n) to find, then O(n) to remove

    def __getitem__(self, index):
        """returns the item with the given index in the sorted list. This is also known as selection."""
        return self._L[index]

    def __iter__(self):
        """returns an iterator over the ordered list that yields the items in sorted order. Required for `for` loops."""
        return iter(self._L)

    def __len__(self):
        """returns the length of the ordered list."""
        return len(self._L)

    def __contains__(self, item):
        """returns true if there is an item of the list equal to item."""
        index = self._bs(item, 0, len(self._L) - 1)
        return index != -1


        # You'll have to implement _bs() for this to work

        # The lines below implement contains with different algs.
        # Feel free to try them out, but they are both too slow
        # to pass the tests in gradescope (O(n) instead of O(logn)).

        # return self._contains_list(item)      
        # uses python's default list-search
        # return self._contains_bs_slow(item)    
        # # uses a slow version of binary-search (slicing)

    def _contains_list(self, item):
        """returns True iff there is an item of the list equal to item."""
        # uses pythons built in list search
        # Works, but slow (O(n))
        return item in self._L 

    def _contains_bs_slow(self, item):
        return self.contains_bs_slow(self._L[:], item)
    
    def contains_bs_slow(self, L, item):
        """searches L for item. This is slow since it slices L at every level of recursion"""
        # uses a binary search that is built on slicing
        if len(L) == 0: return False            

        median = len(L) // 2
        if item == L[median]: return True
        elif item < L[median]: return self.contains_bs_slow(L[:median], item)
        else: 
            return self.contains_bs_slow(L[median + 1:], item)
    
    def _bs(self, item, left, right=None):
        """Binary search for item in the ordered list without slicing"""
        if right is None:
            right = len(self._L) - 1

        if left > right:
            return -1

        mid = (left + right) // 2
        
        if self._L[mid] == item:
            return mid
        elif item < self._L[mid]:
            return self._bs(item, left, mid - 1)
        else:
            return self._bs(item, mid + 1, right)


