from product import Product
from customer import Customer
from order import Order
from order_queue import OrderedQueue
from stack import Stack
import copy
class Store():
    '''The main objects in the milestones, uses all the other classes and represents a store'''
    productsListStore = ()
    def __init__(self):
        '''Initializes empty list of customers, products, and orders of the store. Also creates a Queue and a Stack to keep track of orders, along with the count that is initialized to 0'''
        self.customers= []
        self.products = []
        self.orders = []
        self.order_queue = OrderedQueue()
        self.processed = Stack()
        self.order_count = 0
    def add_product(self, product:Product):
        '''Adds an input product to the store only if the product doesn't already exist'''
        if self.find_product(product.get_id()) is None:
            self.products.append(product)
            return(True)
        return(False)
    def find_product(self, product_id:str):
        '''Searches through product list to find a product from it's id'''
        for product in self.products:
            if product.get_id() == product_id:
                return(product)
        return(None)
    def add_customer(self, customer: Customer):
        '''Adds a customer to the store if they aren't already in the store'''
        if self.find_customer(customer.get_id()) is None:
            self.customers.append(customer)
            return(True)
        return(False)
    def find_customer(self, customer_id: str):
        '''Searches through customer list to find a customer from their id'''
        for customer in self.customers:
            if customer.get_id() == customer_id:
                return(customer)
        return(None)
    def find_order(self, order_id:str):
        '''Searches through orders list to find a order from it's id'''
        for o in self.orders:
            if o.get_id() == order_id:
                return o
        return None
    def get_orders(self):
        '''Returns a list of the orders'''
        for o in self.order_queue:
            self.orders.append(o)
        return self.orders
    def checkout(self, customer_id: str):
        '''Gets the customers items, creates an order and clears their cart'''
        if customer_id == None or self.find_customer(customer_id).get_cart().is_empty():
            return None
        else:
            self.order_count += 1
            order = Order(str(self.order_count), self.find_customer(customer_id), ((self.find_customer(customer_id)).get_cart().get_items()))
            self.orders.append(order)
            self.order_queue.enqueue(self.orders[-1])
            self.find_customer(customer_id).get_cart().clear()
            return order
    def process_next_order(self):
        '''Sets the next order in the Queue to processing and returns it after dequeuing it'''
        if self.order_queue.size() > 0:
            order = self.order_queue.dequeue()
            order.set_status("PROCESSING")
            self.processed.push(order)
            return order
        else:
            return None
    def get_order_history(self):
        '''Returns a list of the orders'''
        l = []
        tstack = copy.deepcopy(self.processed)
        for i in range(self.processed.size()):
            l.append(tstack.peek())
            tstack.pop()
        return l