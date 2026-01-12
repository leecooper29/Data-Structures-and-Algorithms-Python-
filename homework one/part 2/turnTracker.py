###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1: Paula Leandro                                               #
# Collaborator 2:                                                             #
# Collaborator 3:                                                             #
###############################################################################

class TurnTrackerNode:
# Hint: This class should look just like the LinkNode class (the doubly linked list version)
    """Responsible for holding a player's identifier"""

    __slots__ = ("player", "prev", "next") #Slots tells python which attributes are allowed

    def __init__(self, player):
        self.player = player
        self.prev = None
        self.next = None

class TurnTracker:
# Hint: This class shares a lot of functionality/logic with the DoublyLinkedList class from the textbook.
# A good place to start is by looking at that DoublyLinkedList class and examining which methods are going
# to be similar to those needed by the TurnTracker. Then start adjusting those methods to suit your needs here.
    """A multiplayer turn tracker with a circular doubly linked list. All of these operations are O(1)"""

    def __init__(self): #A constructor that will make the tracker start clean
        self._head = None
        self._tail = None
        self._length = 0
        self._nextPlayer = None
        self._reversed = False
        self._skipping = False

    def _link_after_tail(self, node): #This helper adds a new node into the circular doubly list when the tracker is empty
        """Insert the node directly after the present tail"""
        if self._length == 0:
            node.prev = node
            node.next = node
            self._head = node
            self._tail = node
            self._nextPlayer = node
            self._length = 1
            return
        
        head = self._head
        tail = self._tail
        node.prev = tail
        node.next = head
        tail.next = node
        head.prev = node
        self._tail = node
        self._length += 1

    def _step(self, node):
        """Move one step in the current direction"""
        return node.prev if self._reversed else node.next
    
    def addPlayer(self, player):
        """Add a player after the current tail, they will become the tail"""
        node = TurnTrackerNode(player)
        self._link_after_tail(node)

    def nextPlayer(self):
        """Return the next player in the turn order based on the current state"""

        if self._length == 0: 
            raise RuntimeError("No players in the turn tracker.")

        if self._skipping: #If true, skip one player before choosing
            self._nextPlayer = self._step(self._nextPlayer)
            self._skipping = False

        current = self._nextPlayer
        player_name = current.player
        self._nextPlayer = self._step(self._nextPlayer)

        return player_name

    def numberOfPlayers(self):
        """Return the number of players in the tracker"""
        return self._length

    def skipNextPlayer(self):
        """The next player in order to be skipped (one-time effect). O(1)."""
        self._skipping = True

    def reverseTurnOrder(self):
        """Reverse the current direction of play."""
        old_reversed = self._reversed
        self._reversed = not self._reversed

        if self._length <= 1 or self._nextPlayer is None:
            return
        last_returned = (self._nextPlayer.prev if not old_reversed
            else self._nextPlayer.next)
        self._nextPlayer = self._step(last_returned)