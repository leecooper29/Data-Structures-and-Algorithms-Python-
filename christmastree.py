def treePattern(n):
    """Prints a Christmas tree pattern of height n."""
    for i in range(n):
        print(' ' * (n - i - 1) + '*' * (2 * i + 1))
    print(' ' * (n - 1) + '|')

print("Christmas Tree Pattern of height 5:")
treePattern(5)

class ChristmasTree():
    """Represents a Christmas tree with height and type."""
    def __init__(self, height, tree_type):
        self.height = height
        self.tree_type = tree_type

    def describe(self):
        """Describes the Christmas tree."""

    def height_in_inches(self):
        """Returns the height of the tree."""
        return self.height * 12
    
    def height_in_feet(self):   
        """Returns the height of the tree in feet."""
        return self.height  

    def decorate(self, decoration):
        """Decorates the tree with a given decoration."""
        print(f"The {self.tree_type} tree has been decorated with {decoration}.")

class ornament_one(ChristmasTree):
    def __init__(self, height, tree_type, ornament_type):
        super().__init__(height, tree_type)
        self.ornament_type = ornament_type

    def show_ornament(self):
        """Displays the type of ornament on the tree."""
        print(f"The tree is decorated with {self.ornament_type} ornaments.")    
    
    def describe(self):
        """Describes the ornamented Christmas tree."""
        print(f" It is {self.tree_type} tree decorated with {self.ornament_type} ornaments.")
        

class ornament_two(ChristmasTree):
    def __init__(self, height, tree_type):
        super().__init__(height, tree_type)

ornamented_tree = ornament_one(6, "Pine", "glass")
ornamented_tree.describe()
ornamented_tree.show_ornament()
print(f"The ornamented tree height in feet: {ornamented_tree.height_in_feet ()} feet")