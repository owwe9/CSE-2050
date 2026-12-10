class Graph_ES():
    def __init__(self, v = None, e = None):
        self.v = set()
        if v is not None:
            for i in v:
                self.add_vertex(i)
        self.e = set()
        if e is not None:
            for i in e:
                self.add_edge(i)
    def __len__(self):
        return len(self.v)
    def __iter__(self):
        return iter(self.v)
    def add_vertex(self, v):
        self.v.add(v)
    def remove_vertex(self, v):
        if v in self.v:
            self.v.remove(v)
        else:
            raise KeyError
    def add_edge(self, e):
        self.e.add(e)
    def remove_edge(self, e):
        if e in self.e:
            self.e.remove(e)
        else:
            raise KeyError
    def _neighbors(self, v):
        neighbors = set()
        for e in self.e:
            if e[0] == v:
                neighbors.add(e[1])
        return neighbors
class Graph_AS():
    def __init__(self, v = None, e = None):
        self.v = set()
        if v is not None:
            for i in v:
                self.add_vertex(i)
        self.neighbors = dict()
        if e is not None:
            for i in e:
                self.add_edge(i)
    def __len__(self):
        return len(self.v)
    def __iter__(self):
        return iter(self.v)
    def add_vertex(self, v):
        self.v.add(v)
    def remove_vertex(self, v):
        if v in self.v:
            self.v.remove(v)
            self.neighbors.pop(v, None)
        else:
            raise KeyError
    def add_edge(self, e):
        a, b = e
        if a not in self.neighbors:
            self.neighbors[a] = set()
        self.neighbors[a].add(b)
    def remove_edge(self, e):
        a, b = e
        if a in self.neighbors and b in self.neighbors[a]:
            self.neighbors[a].remove(b)
        else:
            raise KeyError
    def _neighbors(self, v):
        if v not in self.v:
            raise KeyError
        return self.neighbors.get(v, set())