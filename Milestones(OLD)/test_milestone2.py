import unittest
from order import Order
from linked_list import LinkedList
from stack import Stack
from order_queue import OrderQueue
from store import Store
from product import Product
from customer import Customer
class TestOrder(unittest.TestCase):
    def test_init(self):
        order = Order("1", None, [])
        self.assertEqual(order.get_id(), "01")
        self.assertEqual(order.get_status(), "PENDING")
    def test_set_status(self):
        order = Order("1", None, [])
        order.set_status("PROCESSING")
        self.assertEqual(order.get_status(), "PROCESSING")
        order.set_status("COMPLETE")
        self.assertEqual(order.get_status(), "COMPLETE")
        order.set_status("INVALID")
        self.assertEqual(order.get_status(), "COMPLETE")
    def test_calculate_total(self):
        order = Order("1", None, [])
        self.assertEqual(order.calculate_total(), 0.0)
class TestLinkedList(unittest.TestCase):
    def test_init(self):
        l = LinkedList()
        self.assertEqual(l.size(), 0)
    def test_add_first(self):
        l = LinkedList()
        l.add_first(1)
        self.assertEqual(l.size(), 1)
    def test_add_last(self):
        l = LinkedList()
        l.add_last(1)
        self.assertEqual(l.size(), 1)
    def test_remove_first(self):
        l = LinkedList()
        l.add_first(1)
        l.remove_first()
        self.assertEqual(l.size(), 0)
    def test_get_first(self):
        l = LinkedList()
        l.add_first(1)
        self.assertEqual(l.get_first(), 1)
class TestStack(unittest.TestCase):
    def test_init(self):
        s = Stack()
        self.assertEqual(s.size(), 0)
    def test_push(self):
        s = Stack()
        s.push(1)
        self.assertEqual(s.size(), 1)
    def test_pop(self):
        s = Stack()
        s.push(1)
        s.pop()
        self.assertEqual(s.size(), 0)
    def test_peek(self):
        s = Stack()
        s.push(1)
        self.assertEqual(s.peek(), 1)
class TestOrderQueue(unittest.TestCase):
    def test_init(self):
        q = OrderQueue()
        self.assertEqual(q.size(), 0)
    def test_enqueue(self):
        q = OrderQueue()
        q.enqueue(1)
        self.assertEqual(q.size(), 1)
    def test_dequeue(self):
        q = OrderQueue()
        q.enqueue(1)
        q.dequeue()
        self.assertEqual(q.size(), 0)
    def test_peek(self):
        q = OrderQueue()
        q.enqueue(1)
        self.assertEqual(q.peek(), 1)
class TestStore(unittest.TestCase):
    def test_init(self):
        store = Store()
        self.assertEqual(store.order_count, 0)
        self.assertEqual(store.get_orders(), [])
    def test_add_product(self):
        store = Store()
        product = Product("1", "Product 1", 10.0)
        self.assertTrue(store.add_product(product))
        self.assertFalse(store.add_product(product))
    def test_add_customer(self):
        store = Store()
        customer = Customer("1", "Customer 1")
        self.assertTrue(store.add_customer(customer))
        self.assertFalse(store.add_customer(customer))
    def test_checkout(self):
        store = Store()
        customer = Customer("1", "Customer 1")
        store.add_customer(customer)
        product = Product("1", "Product 1", 10.0)
        store.add_product(product)
        customer.get_cart().add_product(product)
        order = store.checkout("1")
        self.assertIsNotNone(order)
        self.assertEqual(order.get_id(), "01")
        self.assertEqual(order.calculate_total(), 10.0)
unittest.main()