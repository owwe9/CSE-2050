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
        if self._head is None:
            return None
        return self._head.item
    def get_tail(self):
        """Returns the node that is the tail of the link list"""
        if self._tail is None:
            return None
        return self._tail.item
    def add_last(self, item):
        """Uses an item input to constuct a new node and put it at the end of the link list"""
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
        node = Node(item, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._len += 1
    def remove_last(self):
        """Removes the last link/tail in the link list and returns it"""
        if self._head is None:
            raise RuntimeError("Cannot remove from an empty LinkedList")
        if self._head == self._tail:
            removed_node = self._head
            self._head = None
            self._tail = None
        else:
            current = self._head
            while current.link != self._tail:
                current = current.link
            removed_node = self._tail
            current.link = None
            self._tail = current
        self._len -= 1
        return removed_node.item
    def remove_first(self):
        """Removes the first link/head in the link list and returns it"""
        if self._head is None:
            raise RuntimeError("Cannot remove from an empty LinkedList")
        removed_node = self._head
        self._head = self._head.link
        if self._head is None:
            self._tail = None
        self._len -= 1
        return removed_node.item