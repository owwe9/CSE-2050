class PriorityEntry():
    '''Constructs entries used in priority queue'''
    def __init__(self, item, priority, count):
        '''Stores item, its priority, and insertion count'''
        self.item = item
        self.priority = priority
        self.insertion_count = count
    def __lt__(self, other):
        if self.priority == other.priority:
            return self.insertion_count < other.insertion_count
        return self.priority < other.priority
class HeapPriorityQueue():
    '''Constructs a priority queue'''
    def __init__(self):
        '''Creates an empty heap-backed priority queue and initializes the insertion counter'''
        self._entries = []
        self._count = 0
    def insert(self, item, priority):
        '''Adds an entry and restores min-heap property using upheap. Priotities: 1 = Overnight, 2 = Expedited, 3 = Standard. Equal priorities preserve insertion order.'''
        self._entries.append(PriorityEntry(item, priority, self._count))
        self._count += 1
        self._upheap(len(self._entries) - 1)
    def find_min(self):
        '''Returns item with smallest priority without removing it, if equal return earliest inserted item.'''
        return self._entries[0].item
    def remove_min(self):
        '''Removes and returns item with smallest priority and restores heap order using downheap, if equal return earliest inserted item.'''
        L = self._entries
        item = L[0].item
        L[0] = L[-1]
        L.pop()
        self._downheap(0)
        return item
    def __len__(self):
        '''Returns number of entries in priority queue'''
        return len(self._entries)
    def is_empty(self):
        '''Returns True when queue is empty'''
        if self._entries:
            return False
        else:
            return True
    def _parent(self, i):
        '''Helper method that returns the parent'''
        return (i - 1) // 2
    def _children(self, i):
        '''Helper method that returns the children'''
        left = 2 * i + 1
        right = 2 * i + 2
        return range(left, min(len(self._entries), right + 1))
    def _swap(self, a, b):
        '''Helper method that swaps the two entries'''
        L = self._entries
        L[a], L[b] = L[b], L[a]
    def _upheap(self, i):
        '''Helper method that upheaps an index'''
        L = self._entries
        parent = self._parent(i)
        if i > 0 and L[i] < L[parent]:
            self._swap(i, parent)
            self._upheap(parent)
    def _downheap(self, i):
        '''Helper method that downheaps an index'''
        L = self._entries
        children = self._children(i)
        if children:
            child = min(children, key = lambda x: L[x])
            if L[child] < L[i]:
                self._swap(i, child)
                self._downheap(child)