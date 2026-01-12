class LLNode:
    def __init__(self, data, link=None):
        """A linked list node"""
        self.data = data
        self.link = link

    def __len__(self):
        """Recursively calculates how many items are in LL starting at this node"""
        if self.link is None:
            return 1
        return 1 + len(self.link)

    def __repr__(self):
        """Recursively prints all nodes"""
        return ''.join(self._repr([]))

    def _repr(self, item_list):
        if self.link is None:
            item_list.append(f"{self.data}")
        else:
            item_list.append(f"{self.data} ->")
            self.link._repr(item_list)
        return item_list

    def get_tail(self):
        """Recursively gets the item stored in the tail node"""
        if self.link is None:
            return self.data
        return self.link.get_tail()

    def add_last(self, item):
        """Recursively adds an item to the end of the linked list"""
        if self.link is None:
            self.link = LLNode(item)
        else:
            self.link.add_last(item)

    def sum_all(self):
        """Recursively sums all values in the list"""
        if self.link is None:
            return self.data
        return self.data + self.link.sum_all()

    def reverse(self, prev=None):
        """Recursively reverses the list and returns the new head"""
        next_node = self.link
        self.link = prev
        if next_node is None:
            return self
        return next_node.reverse(self)


class LinkedList:
    def __init__(self, items=None):
        """Initializes a new empty LinkedList"""
        self._head = None
        if items is not None:
            for item in items:
                self.add_last(item)

    def add_first(self, item):
        """Adds to beginning of Linked List"""
        self._head = LLNode(item, self._head)

    def remove_first(self):
        """Removes and returns first item"""
        if self._head is None:
            raise RuntimeError('Cannot remove from an empty list.')
        item = self._head.data
        self._head = self._head.link
        return item

    def __repr__(self):
        """Recursively prints the Linked List"""
        return repr(self._head)

    def __len__(self):
        return len(self._head) if self._head else 0

    def add_last(self, item):
        if self._head is None:
            return self.add_first(item)
        self._head.add_last(item)

    def sum_all(self):
        return self._head.sum_all() if self._head else 0

    def reverse(self):
        self._head = self._head.reverse() if self._head else None

    def get_tail(self):
        return self._head.get_tail() if self._head else None