from entry import Entry
class HashMapping:
    '''stores enties in lists'''
    def __init__(self, size = 2):
        '''creates empy list for entries'''
        self._size = size
        self._l = []*self._size
    def put(self, key, value):
        '''adds or updates a entry'''
        e = self._entry(key)
        if e is not None:
            e.value = value
        else:
            self._l.append(Entry(key, value))
    def get(self, key):
        '''returns value of a given key'''
        e = self._entry(key)
        if e is not None:
            return e.value
        else:
            raise KeyError
    def __contains__(self, key):
        '''returns True when the key is in mapping else False'''
        if self._entry(key) is None:
            return False
        else:
            return True
    def __len__(self):
        '''returns number of entries'''
        return self._size
    def rehash(self):
        '''creates more buckets'''
        temp = self._l
        self._size *= 2
        self._l = []*self._size
        for b in temp:
            for k, v in b.items():
                i = self._l(k)
                i[k] = v
    def _entry(self, key):
        '''helper method that returns entry of a given key'''
        for e in self._l:
            if e.key == key:
                return e
        return None
    def items(self):
        '''returns all the items in the mapping'''
        return ((e.key, e.value) for e in self._l)