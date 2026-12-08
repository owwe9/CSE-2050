class Entry:
    def __init__(self, item, priority):
        self.item = item
        self.priority = priority
    def __lt__(self, other):
        return self.priority < other.priority
    def __eq__(self, other):
        return self.priority == other.priority and self.item == other.item
class PQ_UL:
    def __init__(self):
        self.PQ = []
    def __len__(self):
        return len(self.PQ)
    def insert(self, item, priority):
        self.PQ.append(Entry(item, priority))
    def find_min(self):
        min = self.PQ[0]
        for e in self.PQ:
            if e < min:
                min = e
        return min
    def remove_min(self):
        self.PQ.sort(reverse = True)
        return self.PQ.pop()
class PQ_OL:
    def __init__(self):
        self.PQ = []
    def __len__(self):
        return len(self.PQ)
    def insert(self, item, priority):
        self.PQ.append(Entry(item, priority))
        self.PQ.sort(reverse = True)
    def find_min(self):
        return self.PQ[-1]
    def remove_min(self):
        return self.PQ.pop()