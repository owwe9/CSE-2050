class Node():
    def __init__(self, item, link:None):
        self.item = item
        self.link = link
    def __repr__(self):
        return()
class LinkedList():
    _head = None
    _tail = None
    _len = 0
    def __init__(self, items:None):
        temp = self._head
        for i in items:
            if self._head == None:
                self._head=Node(i, i.link)
            else:
                self._head.link = Node(i, i.link)
        len += 1
        for i in len(items):
            if temp.link == None:
                self._tail = temp
            else:
                temp = temp.link
    def __len__(self):
        return self._len
    def get_head(self):
        return self._head
    def get_tail(self):
        return self._tail
    def add_last(self, item):
        self._tail.link = item
        self._tail = item
        self._len += 1
    def add_first(self, item):
        item.link = self._tail
        self._tail = item
        self._len += 1
    def remove_last(self):
        temp = self._head
        while temp.link.link!=None:
            temp = temp.link
        temp.link = None
        self._tail = temp
    def remove_first(self):
        self._head = self._head.link
        self._len -= 1