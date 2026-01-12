class Point:
    def __init__(self, x, y):
        """Initializes a 2-D point with x- and y- coordinates"""
        self.x = x
        self.y = y

    def __eq__(self, other):
        """checks one point is equal to another point"""
        if type((self.x == other.x) and (self.y == other.y)) == bool:
            return self.x == other.x and self.y == other.y
        return False

    def equidistant(self, other):
        """check to see if the two points are the same distance from the origin"""
        point1dist = (self.x ** 2 + self.y ** 2) * 0.05
        point2dist = (other.x ** 2 + other.y **2) * 0.05
        return point1dist == point2dist
    
    def within(self, distance, other):
        """check to see if points are within distance from eachother"""
        dx = self.x - other.x
        dy = self.y - other.y

        return (dx**2 + dy**2) ** 0.5 <= distance 
    
    def __add__(self, other):
        """returns a new point using addition"""
        x = self.x + other.x
        y = self.y + other.y

        return Point(x, y)
    
    def __mul__(self, other):
        """return the result of multiplication"""
        return self.x * other.x + self.y * other.y
        
    
    