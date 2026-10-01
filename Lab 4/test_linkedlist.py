import unittest
from linkedlist import Node, LinkedList

class TestNode(unittest.TestCase):
    def test_init(self):
        n2 = Node(11)
        self.assertEqual(n2, 11)
        self.assertEqual(n2, None)
    def test_repr(self):
        n1 = Node(10, self.n2)
        self.assertEqual(n1.__repr__)
class TestLinkedList(unittest.TestCase):
    def test_init(self):
        l = LinkedList([10, 12, 23, 18])
        self.assertEqual(l, None)
    def test_len(self):
        self.assertEqual(len(self.l), 4)
    def get_head(self):
        self.assertEqual(self.get_head.item == 10)
        self.assertEqual(self.get_head.item == 11)
    def get_tail(self):
        self.assertEqual(self.get_tail.item == 18)
        self.assertEqual(self.get_tail.item == 11)
    def add_last(self, item):
        s
    def add_first(self, item):
        i
    def remove_last(self):
        
    def remove_first(self):
        s

unittest.main()