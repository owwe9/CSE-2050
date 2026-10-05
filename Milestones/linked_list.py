from node import Node
class LinkedList():
    '''Uses Node object and makes them into a list and gives functionality of the Linked List type'''
    def __init__(self):
        '''Initializes the head, tail, and size, to start as if the linked list is empty'''
        self._head = None
        self._tail = None
        self._size = 0
    def size(self):
        '''Returns length of the linked list'''
        return self._size
    def get_first(self):
        '''Returns the Node at the start of the linked list(or None if its empty)'''
        if self._head is None:
            return None
        return self._head.data
    def add_last(self, data):
        '''Constructs a Node object from the data input and puts the Node at the end of the linked list'''
        node = Node(data)
        if self._head is None:
            self._head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1
    def add_first(self, data):
        '''Constructs a Node object from the data input and puts the Node at the start of the linked list'''
        node = Node(data, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1
    def remove_first(self):
        '''Removes the Node at the start of the linked list by unlinking it'''
        if self._head is None:
            raise RuntimeError("Cannot remove from an empty LinkedList")
        removed_node = self._head
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return removed_node.data
    def is_empty(self):
        '''Returns a boolean value based on if the linked list is empty or not'''
        if self._size == 0:
            return True
        else:
            return False