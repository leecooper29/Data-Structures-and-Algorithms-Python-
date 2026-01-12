class BSTNode:
    def __init__(self, data, parent=None):
        self.data = data
        self.parent = parent
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None
    ################ Task 1 ################
    def insert(self, data):
        # use helper _add_child method to add children to existing parent
        if self.root is None:
            self.root = BSTNode(data)
        else:
            # add the data to the specified parent node
            self._add_child(data, self.root)

    def _add_child(self, data, p_node):
        # duplicate items cannot be added
        if data == p_node.data:
            return
        
        if data < p_node.data:
            if p_node.left:
                self._add_child(data, p_node.left)
            else:
                p_node.left = BSTNode(data, parent=p_node)
        else:
            if p_node.right:
                self._add_child(data, p_node.right)
            else:
                p_node.right = BSTNode(data, parent=p_node)

    def get_max(self):
        # retrieve the appropriate node with the help of helper method _get_right_child
        if self.root:
            node = self._get_right_child(self.root)
            return node.data
        return None

    def _get_right_child(self, node):
        # retrieves the maximum element in the bst using the helper method  
        if node.right:
            return self._get_right_child(node.right)
        return node

    def get_min(self):
        # retrieve the appropriate node with the help of helper method _get_left_child
        if self.root:
            node = self._get_left_child(self.root)
            return node.data
        return None

    def _get_left_child(self, node):
        if node.left:
            return self._get_left_child(node.left)
        return node

    def traverse_in_order(self, node, traversed_data):
        if node:
            self.traverse_in_order(node.left, traversed_data)
            traversed_data.append(node.data)
            self.traverse_in_order(node.right, traversed_data)

    def delete(self, data):
        self.root = self._remove_node(self.root, data)

    def _remove_node(self, node, data):
        if node is None:
            return None

        if data < node.data:
            node.left = self._remove_node(node.left, data)
        elif data > node.data:
            node.right = self._remove_node(node.right, data)
        else:            
            if node.left is None and node.right is None:
                return None
            
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            
            successor = self._get_left_child(node.right)
            node.data = successor.data
            
            node.right = self._remove_node(node.right, successor.data)
        return node
     
    def _get_predecessor(self, node):
        # helper to find predecessor (rightmost node in left subtree)
        if node.right:
            return self._get_predecessor(node.right)
        return node

    ################ Task 2 ################
    def traverse_pre_order(self, node, traversed_data):
        if node:
            traversed_data.append(node.data)
            self.traverse_pre_order(node.left, traversed_data)
            self.traverse_pre_order(node.right, traversed_data)

    def traverse_post_order(self, node, traversed_data):
        if node:
            self.traverse_post_order(node.left, traversed_data)
            self.traverse_post_order(node.right, traversed_data)
            traversed_data.append(node.data)

if __name__ == "__main__":
    BST = BinarySearchTree()

    random_data = [12, 4, 20, 8, 1, 16, 27]
    for data in random_data:
        BST.insert(data)

    print("Testing Max...")
    assert(BST.get_max() == 27)
    print("PASSED!")

    print()
    print("Testing Min...")
    assert(BST.get_min() == 1)
    print("PASSED!")

    print()
    print("Testing In-order Traversal...")
    traversed_data = []
    BST.traverse_in_order(BST.root, traversed_data)
    assert(traversed_data == [1, 4, 8, 12, 16, 20, 27])
    print("PASSED!")

    print()
    print("Testing Deletion of root node with two children...")
    BST.delete(12)
    traversed_data = []
    BST.traverse_in_order(BST.root, traversed_data)
    assert(traversed_data == [1, 4, 8, 16, 20, 27])
    print("PASSED!")

    print()
    print("Checking new root after deletion...")
    # Assertion corrected to expect 16, the in-order successor.
    assert(BST.root.data == 16)
    print("VERIFIED!")

    ########## Task2 ##########
    print()
    print("########## Task 2 ##########")
    BST2 = BinarySearchTree()
    random_data = [12, 4, 20, 8, 1, 16, 27]
    for data in random_data:
        BST2.insert(data)

    print()
    print("Testing Pre-order Traversal...")
    traversed_data = []
    BST2.traverse_pre_order(BST2.root, traversed_data)
    assert(traversed_data == [12, 4, 1, 8, 20, 16, 27])
    print("PASSED!")

    print()
    print("Testing Post-order Traversal...")
    traversed_data = []
    BST2.traverse_post_order(BST2.root, traversed_data)
    assert(traversed_data == [1, 8, 4, 16, 27, 20, 12])
    print("PASSED!")