class Node():
    """Node class is used in ListList class"""
    def __init__(self, item, link=None):
        """Initializes the items and links for the node"""
        self.item = item
        self.link = link
    def __repr__(self):
        """Returns the text when str is called on a node class"""
        return f"Node({self.item})"
class LinkedList():
    """LinkedList class has Node classes constucted inside"""
    def __init__(self, items=None):
        """Initializes the values needed to be known for a link list"""
        self._head = None
        self._tail = None
        self._len = 0
        if items is not None:
            for item in items:
                self.add_last(item)
    def __len__(self):
        """Returns the length of the link list"""
        return self._len
    def get_head(self):
        """Returns the node that is the head of the link list"""
        return self._head
    def get_tail(self):
        """Returns the node that is the tail of the link list"""
        return self._tail
    def add_last(self, item):
        """Uses an item input to constuct a new node and put it at the end of the link list"""
        if type(item) == Node:
            node = item
            node.link = None
        else:
            node = Node(item)
        if self._head is None:
            self._head = node
            self._tail = node
        else:
            self._tail.link = node
            self._tail = node
        self._len += 1
    def add_first(self, item):
        """Uses an item input to constuct a new node and put it at the start of the link list"""
        if type(item) == Node:
            node = item
            node.link = self._head
        else:
            node = Node(item, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._len += 1
    def remove_last(self):
        """Removes the last link/tail in the link list and returns it"""
        if self._head is None:
            raise RuntimeError("Cannot remove from an empty LinkedList")
        removed_node = self._tail
        if self._head == self._tail:
            self._head = None
            self._tail = None
        else:
            temp = self._head
            while temp.link != self._tail:
                temp = temp.link
            temp.link = None
            self._tail = temp
        self._len -= 1
        removed_node.link = None
        return removed_node
    def remove_first(self):
        """Removes the first link/head in the link list and returns it"""
        if self._head is None:
            raise RuntimeError("Cannot remove from an empty LinkedList")
        removed_node = self._head
        self._head = self._head.link
        self._len -= 1
        if self._head is None:
            self._tail = None
        removed_node.link = None
        return removed_node
i = [1, 3, 56, 23]
l = LinkedList(i)
print(len(l))
print(l.get_head())
print(l.get_tail())
l.add_last(13)
print(l.get_tail())
print(len(l))
l.remove_first()
print(l.get_head())
print(len(l))
l.remove_last()
print(l.get_tail())
print(len(l))