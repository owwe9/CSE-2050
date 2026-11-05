from product import Product
from customer import Customer
from order import Order
from order_queue import OrderQueue
from stack import Stack
from algorithms import recursive_total_price, fewest_coins, bubble_sort, selection_sort, insertion_sort, binary_search
class Store():
    '''The main objects in the milestones, uses all the other classes and represents a store'''
    productsListStore = ()
    def __init__(self):
        '''Initializes empty list of customers, products, and orders of the store. Also creates a Queue and a Stack to keep track of orders, along with the count that is initialized to 0'''
        self.customers= []
        self.products = []
        self.orders = []
        self.order_queue = OrderQueue()
        self.processed = Stack()
        self.order_count = 1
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
        return self.orders
    def checkout(self, customer_id: str):
        '''Gets the customers items, creates an order and clears their cart'''
        customer = self.find_customer(customer_id)
        if customer is None:
            return None
        cart = customer.get_cart()
        if cart is None or cart.is_empty():
            return None
        order = Order(str(self.order_count), customer, cart.get_items())
        self.orders.append(order)
        self.order_count += 1
        self.order_queue.enqueue(order)
        cart.clear()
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
        history = []
        for _ in range(self.processed.size()):
            history.append(self.processed.pop())
        for order in reversed(history):
            self.processed.push(order)
        return history
    def bubble_sort_products(self):
        '''Sorts the products by id using bubble sort'''
        bubble_sort(self.products)
    def selection_sort_products(self):
        '''Sorts the products by id using selection sort'''
        selection_sort(self.products)
    def insertion_sort_products(self):
        '''Sorts the products by id using insertion sort'''
        insertion_sort(self.products)
    def binary_search_product(self, product_id:str):
        '''Searches the sorted products by id and returns the product or None'''
        index = binary_search(self.products, product_id)
        if index == -1:
            return(None)
        else:
            return(self.products[index])
    def recursive_catalog_total(self):
        '''Returns the total price of all the products using recursion'''
        return(recursive_total_price(self.products))
    def calculate_change(self, coins:list[int], amount:int):
        '''Returns the minimum number of coins or -1 if change is impossible'''
        return(fewest_coins(coins, amount))