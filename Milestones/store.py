from product import Product
from customer import Customer
class Store():
    productsListStore = ()
    def __init__(self):
        self.customers= []
        self.products = []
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