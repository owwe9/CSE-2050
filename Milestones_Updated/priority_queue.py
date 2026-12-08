class PriorityEntry():
    '''Constructs entries used in priority queue'''
    def __init__(self, item, priority):
        '''Stores item and its priority'''
        self.item = item
        self.priority = priority
class HeapPriorityQueue():
    '''Constructs a priority queue'''
    def __init__(self):
        '''Creates an empty heap-backed priority queue and initializes the insertion counter'''
        self._entries = []
    def insert(self, item, priority):
        '''Adds an entry and restores min-heap property using upheap. Priotities: 1 = Overnight, 2 = Expedited, 3 = Standard. Equal priorities preserve insertion order.'''

    def find_min(self):
        '''Returns item with smallest priority without removing it, if equal return earliest inserted item.'''

    def remove_min(self):
        '''Removes and returns item with smallest priority and restores heap order using downheap, if equal return earliest inserted item.'''

    def __len__(self):
        '''Returns number of entries in priority queue'''

    def is_empty(self):
        '''Returns True when queue is empty'''
