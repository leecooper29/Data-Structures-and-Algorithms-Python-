from BSTMap import BSTMap, BSTNode # provided for you

# Inherit from BSTMap, but overload `newnode` to use this one instead
class MyBSTMap(BSTMap):
    
    def newnode(self, key, value = None): 
        return MyBSTNode(key, value)    # overloads the `newnode` method to use MyBSTNode() instead of BSTNode()

    # TODO: implement the three methods below
    def __eq__(self, other):
        """ADD DOCSTRING"""
             # The heavy lifting here is done in the corresponding
             # function in MyBSTNode - just tell it which node to
             # start with.  
        if not isinstance(other, BSTMap):
            return False
        
        return self.root == other.root

class MyBSTNode(BSTNode):
    newnode = MyBSTMap.newnode  # overloads the `newnode` method to use the correct Node class

    # TODO: implement the method below
    def __eq__(self, other):
        """
        Recursively check if two BST nodes (and their subtrees) are equal.
        Two nodes are equal if:
        1. Both are None, OR
        2. Both have the same key and value, AND
        3. Their left subtrees are equal, AND
        4. Their right subtrees are equal
        """
     # Base case: if both are None, they're equal
        if self is None and other is None:
            return True
        
        if self is None or other is None:
            return False
        
        if self.key != other.key or self.value != other.value:
            return False
        
        left_equal = (self.left is None and other.left is None) or \
                     (self.left is not None and self.left == other.left)
        
        right_equal = (self.right is None and other.right is None) or \
                      (self.right is not None and self.right == other.right)
        
        return left_equal and right_equal