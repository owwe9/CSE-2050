from product import Product
from customer import Customer
from order import Order
from order_queue import OrderedQueue
from stack import Stack
class Store():
    productsListStore = ()
    def __init__(self):
        self.customers= []
        self.products = []
        self.orders = []
        self.order_queue = OrderedQueue()
        self.processed = Stack()
        self.order_count = 0
    def add_product(self, product:Product):
        if self.find_product(product.get_id()) is None:
            self.products.append(product)
            return(True)
        return(False)
    def find_product(self, product_id:str):
        for product in self.products:
            if product.get_id() == product_id:
                return(product)
        return(None)
    def add_customer(self, customer: Customer):
        if self.find_customer(customer.get_id()) is None:
            self.customers.append(customer)
            return(True)
        return(False)
    def find_customer(self, customer_id: str):
        for customer in self.customers:
            if customer.get_id() == customer_id:
                return(customer)
        return(None)
    def find_order(self, order_id:str):
        for o in self.orders:
            if o.get_id() == order_id:
                return o
        return None
    def get_orders(self):
        for o in self.order_queue:
            self.orders.append(o)
        return self.orders
    def checkout(self, customer_id: str):
        if customer_id == "" or self.find_customer(customer_id).get_cart().is_empty():
            return None
        else:
            self.order_count += 1
            self.orders.append(Order(self, str(self.order_count), self.find_customer(customer_id), ((self.find_customer(customer_id)).get_cart().get_items())))
            self.order_queue.enqueue(self.orders[-1])
            self.find_customer(customer_id).get_cart().clear()
    def process_next_order(self):
        order = self.order_queue.dequeue()
        order.set_status("PROCESSING")
        return order
    def get_order_history(self):
        l = []
        for o in self.processed:
            l.append(o)
        return l