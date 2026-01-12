from DoublyLinkedList import DLLNode, DoublyLinkedList

class UniqueDLL(DoublyLinkedList):
    """"remove duplicates from a doubly linked list"""
    def remove_dups(self):
        seen = set()
        curr = self._head

        while curr:
            if curr.item in seen:
                if curr.prev:
                    curr.prev.link = curr.link
                if curr.link:
                    curr.link.prev = curr.prev
                if curr is self._tail:
                    self._tail = curr.prev
                self._len -= 1
            else:
                seen.add(curr.item)

            curr = curr.link
        return None
            
	