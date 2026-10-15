from customer import Customer
from product import Product
class Order():
    '''Creates an order object that stracks the items, id, customer, and the status of the order'''
    def __init__(self, order_id: str, customer: Customer, items: list[Product]):
        '''Initializes values and sets the status to pending'''
        self.order_id = order_id if order_id.startswith("O") else f"O{order_id}" #This painstaking line ensures the order starts with O as shown in the implementation.
        self.customer = customer
        self.items = items.copy()
        self.status = "PENDING"
    def get_id(self):
        '''Returns the order id'''
        return self.order_id
    def get_customer(self):
        '''Returns the customer object'''
        return self.customer
    def get_items(self):
        '''Returns the list of products'''
        return self.items
    def get_status(self):
        '''Returns the order status'''
        return self.status
    def set_status(self, status: str):
        '''Sets the status to one of the three posibilities(pending, processing, complete)'''
        if status in {"PENDING", "PROCESSING", "COMPLETE", "COMPLETED"}:
            self.status = status
    def calculate_total(self):
        '''Calculates the total price of all of the items in the order'''
        total = 0.0
        for i in self.items:
            total = total + i.get_price()
        return total