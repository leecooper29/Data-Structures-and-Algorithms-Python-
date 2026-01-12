import unittest
from Point import Point # import class Point from file Point.py

class TestPoint(unittest.TestCase):
    def setUp(self):
        """Create some points for future tests"""
        self.p1 = Point(3, 4)
        self.p2 = Point(5, 6)
        self.p12 = Point(3, 4)

    def test_init(self):
        """Tests that points are initialied with the correct attributes"""        
        self.assertEqual(self.p1.x, 3)
        self.assertEqual(self.p1.y, 4)

        self.assertEqual(self.p2.x, 5)
        self.assertEqual(self.p2.y, 6)

    def test_eq(self):
        """checks one point is equal to another point"""
        self.assertEqual(self.p1.__eq__(self.p12), True)  
        self.assertNotEqual(self.p1.__eq__(self.p2), True)

    def test_equidistant(self):
        """check to see if the two points are the same distance from the origin"""
        self.assertEqual(self.p1.__eq__(self.p12), True)
        self.assertNotEqual(self.p1.__eq__(self.p1), False)

    def test_within(self):
        """"check to see if points are within distance from eachother"""
        self.assertEqual(self.p1.within(10, self.p12), True)
        self.assertNotEqual(self.p1.within(1, self.p2), True)
    
    def test_add(self):
        """test a new point using addition"""
        self.p1plusp2 = Point(8, 10)
        self.assertEqual(self.p1 + self.p2, Point(8, 10))
        self.assertNotEqual(self.p1 + self.p12, Point(8, 10))

    def test_mul(self):
        """test the result of multiplication"""
        self.assertEqual(self.p1 * self.p2, 39)

    

unittest.main() # This line tells unittest to 
                #    1) create an object for every untitest.TestCase class
                #    2) Run every method that begins with 'test' in those objects