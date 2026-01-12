from solve_puzzle import solve_puzzle as puzzle
import unittest

class TestSolvePuzzle(unittest.TestCase):
    def testClockwise(self):
        """Tests a board solvable using only CW moves"""
        self.assertEqual(puzzle([2, 7, 2, 1, 2, 6, 0]), True)

    def testCounterClockwise(self):
        """Tests a board solvable using only CCW moves"""
        self.assertEqual(puzzle([5, 3, 1, 2, 0, 4]), True)

    def testMixed(self):
        """Tests a board solvable using a combination of CW and CCW moves"""
        self.assertEqual(puzzle([1, 4, 2, 0, 3, 5, 7]), True)
        
    def testUnsolvable(self):
        """Tests an unsolvable board"""
        self.assertEqual(puzzle([3, 1, 0, 0, 0]), False)

if __name__ == "__main__":
    unittest.main()
