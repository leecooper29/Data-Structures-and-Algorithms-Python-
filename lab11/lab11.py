class Graph_ES:
    """Graph implementation using Edge Set"""
    
    def __init__(self, V=None, E=None):
        self._vertices = set(V) if V else set()
        self._edges = set()
        if E:
            for e in E:
                self._edges.add((e[0], e[1]))
                self._vertices.add(e[0])
                self._vertices.add(e[1])
    
    def __len__(self):
        return len(self._vertices)
    
    def __iter__(self):
        return iter(self._vertices)
    
    def add_vertex(self, v):
        self._vertices.add(v)
    
    def remove_vertex(self, v):
        if v not in self._vertices:
            raise KeyError(f"Vertex {v} not in graph")
        self._vertices.remove(v)
        self._edges = {e for e in self._edges if v not in e}
    
    def add_edge(self, e):
        self._vertices.add(e[0])
        self._vertices.add(e[1])
        self._edges.add((e[0], e[1]))
    
    def remove_edge(self, e):
        edge = (e[0], e[1])
        if edge not in self._edges:
            raise KeyError(f"Edge {e} not in graph")
        self._edges.remove(edge)
    
    def _neighbors(self, v):
        neighbors = set()
        for e in self._edges:
            if e[0] == v:
                neighbors.add(e[1])
            elif e[1] == v:
                neighbors.add(e[0])
        return neighbors


class Graph_AS:
    """Graph implementation using Adjacency Set"""
    
    def __init__(self, V=None, E=None):
        self._adj = {}
        if V:
            for v in V:
                self._adj[v] = set()
        if E:
            for e in E:
                if e[0] not in self._adj:
                    self._adj[e[0]] = set()
                if e[1] not in self._adj:
                    self._adj[e[1]] = set()
                self._adj[e[0]].add(e[1])
    
    def __len__(self):
        return len(self._adj)
    
    def __iter__(self):
        return iter(self._adj)
    
    def add_vertex(self, v):
        if v not in self._adj:
            self._adj[v] = set()
    
    def remove_vertex(self, v):
        if v not in self._adj:
            raise KeyError(f"Vertex {v} not in graph")
        for u in self._adj:
            self._adj[u].discard(v)
        del self._adj[v]
    
    def add_edge(self, e):
        if e[0] not in self._adj:
            self._adj[e[0]] = set()
        if e[1] not in self._adj:
            self._adj[e[1]] = set()
        self._adj[e[0]].add(e[1])
    
    def remove_edge(self, e):
        if e[0] not in self._adj or e[1] not in self._adj[e[0]]:
            raise KeyError(f"Edge {e} not in graph")
        self._adj[e[0]].remove(e[1])
    
    def _neighbors(self, v):
        return iter(self._adj.get(v, set()))