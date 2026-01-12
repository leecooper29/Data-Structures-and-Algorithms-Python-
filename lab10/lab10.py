class Entry:
    """Entry class for priority queue items."""
    def __init__(self, item, priority):
        self.item = item
        self.priority = priority
    
    def __lt__(self, other):
        # returns True if self has lower priority than other, false otherwise   
        if self.priority < other.priority:
            return True
        else: 
            return False
    
    def __eq__(self, other):
        # returns true if the two entries are equal (same item and same priority)
        if self.priority == other.priority and self.item == other.item:
            return True

class PQ_UL:
    """Priority Queue using an Unordered List."""
    def __init__(self):
        self._data = []
    
    def __len__(self):
        # returns number of items in the priority queue
        return len(self._data)
    
    def insert(self, item, priority):
        # adds item with given priority
        self._data.append(Entry(item, priority))
    
    def find_min(self):
        # returns but does not remove the item with minimal priority
        if len(self._data) == 0:
            raise IndexError("Priority queue is empty")
        return min(self._data)
    
    def remove_min(self):
        # returns and removes item with minimal priority
        if len(self._data) == 0:
            raise IndexError("Priority queue is empty")
        min_entry = min(self._data)
        self._data.remove(min_entry)
        return min_entry  

class PQ_OL:
    """Priority Queue using an Ordered List."""
    def __init__(self):
        self._data = []
    
    def __len__(self):
        return len(self._data)
    
    def insert(self, item, priority):
         # adds item with given priority
        self._data.append(Entry(item, priority))
        self._data.sort(reverse=True)  
    
    def find_min(self):
        # returns but does not remove the item with minimal priority
        if len(self._data) == 0:
            raise IndexError("Priority queue is empty")
        return self._data[-1]
    
    def remove_min(self):
         # returns and removes item with minimal priority
        if len(self._data) == 0:
            raise IndexError("Priority queue is empty")
        return self._data.pop()  
    
