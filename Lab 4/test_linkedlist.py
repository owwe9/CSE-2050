import unittest
from linkedlist import Node, LinkedList

class TestNode(unittest.TestCase):
    def test_init(self):
        n2 = Node(11)
        self.assertEqual(n2.item, 11)
        self.assertEqual(n2.link, None)
    def test_repr(self):
        n2 = Node(11)
        n1 = Node(10, n2)
        self.assertEqual(repr(n1), "Node(10)")
class TestLinkedList(unittest.TestCase):
    def setUp(self):
        self.l = LinkedList([10, 12, 23, 18])
    def test_init(self):
        l = LinkedList([10, 12, 23, 18])
        self.assertIsNotNone(l.get_head())
    def test_len(self):
        self.assertEqual(len(self.l), 4)
    def test_get_head(self):
        self.assertEqual(self.l.get_head().item, 10)
    def test_get_tail(self):
        self.assertEqual(self.l.get_tail().item, 18)
    def test_add_last(self):
        self.l.add_last(34)
        self.assertEqual(self.l.get_tail().item, 34)
    def test_add_first(self):
        self.l.add_first(24)
        self.assertEqual(self.l.get_head().item, 24)
    def test_remove_last(self):
        node = self.l.remove_last()
        self.assertEqual(node.item, 18)
    def test_remove_first(self):
        node = self.l.remove_first()
        self.assertEqual(node.item, 10)
if __name__ == '__main__':
    unittest.main()