from node import Node
class LinkedList():
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0
    def size(self):
        return self._size
    def get_first(self):
        if self._head is None:
            return None
        return self._head.item
    def add_last(self, data):
        node = Node(data)
        if self._head is None:
            self._head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1
    def add_first(self, data):
        node = Node(data, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1
    def remove_first(self):
        if self._head is None:
            raise RuntimeError("Cannot remove from an empty LinkedList")
        removed_node = self._head
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return removed_node.data
    def is_empty(self):
        if self._size == 0:
            return True
        else:
            return False