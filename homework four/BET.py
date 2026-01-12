import itertools

class BETNode:
    """Node for binary expression tree"""
    # Don't modify the provided code below - start working at add_left()

    # Some class variables (no need to make a copy of these for every node)
    # access these with e.g. `BETNode.OPERATORS`
    OPERATORS = {'+', '-', '*', '/'}
    CARD_VAL_DICT = {'A':1, '1':1, '2':2, '3':3, '4':4,
                     '5':5, '6':6, '7':7, '8':8, '9':9,
                     '10':10, 'J':11, 'Q':12, 'K':13}

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

    # These are proficed for you - do not modify. They let you hash BETs (so they can be stored in sets)
    # and compare them (so you can write unittests more easily).
    def __eq__(self, other):
        """Two nodes are equal if their values are equal and their subtrees are (recursively) equal"""
        if other is None: return False
        return self.value == other.value and self.left == other.left and self.right == other.right
    
    def __hash__(self):
        """Hash the whole tree (value + left and right subtrees)"""
        return hash((self.value, self.left, self.right))
    
    # START HERE
    def add_left(self, node):
        # add node as the left child
        self.left = node
        return node

    def add_right(self, node):
        # add node as the right child
        self.right = node
        return node

    def evaluate(self):
        """Recursively evaluate the subtree rooted at this BETNode."""
        # Base case: if the value is NOT an operator, it's a card value
        if self.value not in self.OPERATORS:
            if self.value in self.CARD_VAL_DICT:
                return float(self.CARD_VAL_DICT[self.value])
            else:
                return float(self.value)
        
        left_val = self.left.evaluate()
        right_val = self.right.evaluate()
        
        if left_val is None or right_val is None:
            return None
        
        if self.value == "+":
            return left_val + right_val
        elif self.value == "-":
            return left_val - right_val
        elif self.value == "*":
            return left_val * right_val
        elif self.value == "/":
            # handling division by zero
            if right_val == 0:
                return None
            return left_val / right_val

    def __repr__(self):
        if self.value not in self.OPERATORS:
            return str(self.value)

        left_str = repr(self.left)
        right_str = repr(self.right)
        return f"({left_str}{self.value}{right_str})"

def create_trees(cards):
    """
    Generate all possible binary expression trees for a given set of 4 cards.
    Args: cards: A list of 4 card values Returns:
    A set of BETNode trees representing all possible expressions
    """
    trees = set()
    operators = ['+', '-', '*', '/']
    
    # Generate all permutations of the 4 cards
    for card_perm in itertools.permutations(cards):
        c1, c2, c3, c4 = card_perm
        
        for ops in itertools.product(operators, repeat=3):
            op1, op2, op3 = ops
            
            # Shape 1: ((C1 op1 C2) op2 C3) op3 C4
            tree1 = BETNode(op3)
            tree1.add_left(BETNode(op2))
            tree1.left.add_left(BETNode(op1))
            tree1.left.left.add_left(BETNode(c1))
            tree1.left.left.add_right(BETNode(c2))
            tree1.left.add_right(BETNode(c3))
            tree1.add_right(BETNode(c4))
            trees.add(tree1)
            
            # Shape 2: (C1 op1 (C2 op2 C3)) op3 C4
            tree2 = BETNode(op3)
            tree2.add_left(BETNode(op1))
            tree2.left.add_left(BETNode(c1))
            tree2.left.add_right(BETNode(op2))
            tree2.left.right.add_left(BETNode(c2))
            tree2.left.right.add_right(BETNode(c3))
            tree2.add_right(BETNode(c4))
            trees.add(tree2)
            
            # Shape 3: (C1 op1 C2) op2 (C3 op3 C4)
            tree3 = BETNode(op2)
            tree3.add_left(BETNode(op1))
            tree3.left.add_left(BETNode(c1))
            tree3.left.add_right(BETNode(c2))
            tree3.add_right(BETNode(op3))
            tree3.right.add_left(BETNode(c3))
            tree3.right.add_right(BETNode(c4))
            trees.add(tree3)
            
            # Shape 4: C1 op1 ((C2 op2 C3) op3 C4)
            tree4 = BETNode(op1)
            tree4.add_left(BETNode(c1))
            tree4.add_right(BETNode(op3))
            tree4.right.add_left(BETNode(op2))
            tree4.right.left.add_left(BETNode(c2))
            tree4.right.left.add_right(BETNode(c3))
            tree4.right.add_right(BETNode(c4))
            trees.add(tree4)

            # Shape 5: C1 op1 (C2 op2 (C3 op3 C4))
            tree5 = BETNode(op1)
            tree5.add_left(BETNode(c1))
            tree5.add_right(BETNode(op2))
            tree5.right.add_left(BETNode(c2))
            tree5.right.add_right(BETNode(op3))
            tree5.right.right.add_left(BETNode(c3))
            tree5.right.right.add_right(BETNode(c4))
            trees.add(tree5)
    
    return trees

def find_solutions(cards):
    """
    Find all trees that evaluate to 24 for a given set of cards.
    Args: cards: A list of 4 card values
    Returns: A set of string representations of trees that evaluate to 24
    """
    all_trees = create_trees(cards)
    solutions = set()
    
    for tree in all_trees:
        result = tree.evaluate()
        # Check if result is 24 (allowing for floating point precision)
        if result is not None and abs(result - 24.0) < 0.0001:
            solutions.add(repr(tree))
    
    return solutions