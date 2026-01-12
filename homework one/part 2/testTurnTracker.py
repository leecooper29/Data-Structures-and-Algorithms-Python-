import unittest
from turnTracker import TurnTracker

# Implement your unit tests here
class TestTurnTracker(unittest.TestCase):  

    tt = TurnTracker()
    # Add players
    tt.addPlayer("Jake")
    tt.addPlayer("Lina")  
    tt.addPlayer("Tim")
    
    print(tt.nextPlayer(_nextplayer=None))  
    print(tt.nextPlayer(_nextplayer=None)) 
    tt.reverseTurnOrder(_reversed=None)
    print(tt.nextPlayer(_nextplayer=None)) 
    print(tt.nextPlayer(_nextplayer=None)) 
    print(tt.nextPlayer(_nextplayer=None))
    # test number of players
    print(tt.numberOfPlayers())

if __name__ == '__main__':
    unittest.main(argv=[''], exit=False)