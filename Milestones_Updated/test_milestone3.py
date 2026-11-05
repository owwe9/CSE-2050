import unittest
from algorithms import recursive_total_price, fewest_coins, bubble_sort, selection_sort, insertion_sort, binary_search
from store import Store
from product import Product
from customer import Customer
class TestRecursiveTotalPrice(unittest.TestCase):
    '''Tests the recursive total price function'''
    def test_empty(self):
        self.assertEqual(recursive_total_price([]), 0.0)
    def test_one_product(self):
        products = [Product("P100", "Keyboard", 59.99)]
        self.assertAlmostEqual(recursive_total_price(products), 59.99)
    def test_multiple_products(self):
        products = [Product("P300", "Mouse", 29.99), Product("P100", "Keyboard", 59.99), Product("P200", "Headphones", 39.99)]
        original = products.copy()
        self.assertAlmostEqual(recursive_total_price(products), 129.97)
        self.assertEqual(products, original)
class TestFewestCoins(unittest.TestCase):
    '''Tests the minimum number of coins for different amounts'''
    def test_zero(self):
        self.assertEqual(fewest_coins([1, 5, 10], 0), 0)
    def test_exact_coin(self):
        self.assertEqual(fewest_coins([1, 5, 10], 10), 1)
    def test_larger_amount(self):
        self.assertEqual(fewest_coins([1, 5, 10, 25], 300), 12)
    def test_non_greedy(self):
        self.assertEqual(fewest_coins([1, 3, 4], 6), 2)
    def test_impossible(self):
        self.assertEqual(fewest_coins([2, 4], 7), -1)
    def test_no_coins(self):
        self.assertEqual(fewest_coins([], 0), 0)
        self.assertEqual(fewest_coins([], 5), -1)
    def test_separate_calls(self):
        self.assertEqual(fewest_coins([1, 3, 4], 6), 2)
        self.assertEqual(fewest_coins([1, 5], 6), 2)
        self.assertEqual(fewest_coins([2], 6), 3)
class TestSorting(unittest.TestCase):
    '''Tests the three sorting functions'''
    def test_bubble_sort(self):
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        p3 = Product("P300", "Product 3", 30.0)
        products = [p3, p1, p2]
        self.assertIsNone(bubble_sort(products))
        self.assertEqual(products, [p1, p2, p3])
    def test_selection_sort(self):
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        p3 = Product("P300", "Product 3", 30.0)
        products = [p3, p1, p2]
        self.assertIsNone(selection_sort(products))
        self.assertEqual(products, [p1, p2, p3])
    def test_insertion_sort(self):
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        p3 = Product("P300", "Product 3", 30.0)
        products = [p3, p1, p2]
        self.assertIsNone(insertion_sort(products))
        self.assertEqual(products, [p1, p2, p3])
    def test_already_sorted(self):
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        p3 = Product("P300", "Product 3", 30.0)
        for sorter in [bubble_sort, selection_sort, insertion_sort]:
            products = [p1, p2, p3]
            self.assertIsNone(sorter(products))
            self.assertEqual(products, [p1, p2, p3])
    def test_reverse_sorted(self):
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        p3 = Product("P300", "Product 3", 30.0)
        for sorter in [bubble_sort, selection_sort, insertion_sort]:
            products = [p3, p2, p1]
            self.assertIsNone(sorter(products))
            self.assertEqual(products, [p1, p2, p3])
    def test_empty(self):
        for sorter in [bubble_sort, selection_sort, insertion_sort]:
            products = []
            self.assertIsNone(sorter(products))
            self.assertEqual(products, [])
    def test_one_product(self):
        p = Product("P100", "Product 1", 10.0)
        for sorter in [bubble_sort, selection_sort, insertion_sort]:
            products = [p]
            self.assertIsNone(sorter(products))
            self.assertEqual(products, [p])
class TestBinarySearch(unittest.TestCase):
    '''Tests searching products sorted by id'''
    def test_first(self):
        products = [Product("P100", "Product 1", 10.0), Product("P200", "Product 2", 20.0), Product("P300", "Product 3", 30.0)]
        self.assertEqual(binary_search(products, "P100"), 0)
    def test_middle(self):
        products = [Product("P100", "Product 1", 10.0), Product("P200", "Product 2", 20.0), Product("P300", "Product 3", 30.0)]
        self.assertEqual(binary_search(products, "P200"), 1)
    def test_last(self):
        products = [Product("P100", "Product 1", 10.0), Product("P200", "Product 2", 20.0), Product("P300", "Product 3", 30.0)]
        self.assertEqual(binary_search(products, "P300"), 2)
    def test_not_found(self):
        products = [Product("P100", "Product 1", 10.0), Product("P200", "Product 2", 20.0)]
        self.assertEqual(binary_search(products, "P000"), -1)
        self.assertEqual(binary_search(products, "P150"), -1)
        self.assertEqual(binary_search(products, "P999"), -1)
    def test_empty(self):
        self.assertEqual(binary_search([], "P100"), -1)
    def test_one_product(self):
        products = [Product("P100", "Product 1", 10.0)]
        self.assertEqual(binary_search(products, "P100"), 0)
        self.assertEqual(binary_search(products, "P200"), -1)
class TestStore(unittest.TestCase):
    '''Tests the new Store methods and existing order behavior'''
    def test_bubble_sort_products(self):
        store = Store()
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        store.add_product(p2)
        store.add_product(p1)
        original = store.products
        self.assertIsNone(store.bubble_sort_products())
        self.assertIs(store.products, original)
        self.assertEqual(store.products, [p1, p2])
    def test_selection_sort_products(self):
        store = Store()
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        store.add_product(p2)
        store.add_product(p1)
        original = store.products
        self.assertIsNone(store.selection_sort_products())
        self.assertIs(store.products, original)
        self.assertEqual(store.products, [p1, p2])
    def test_insertion_sort_products(self):
        store = Store()
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        store.add_product(p2)
        store.add_product(p1)
        original = store.products
        self.assertIsNone(store.insertion_sort_products())
        self.assertIs(store.products, original)
        self.assertEqual(store.products, [p1, p2])
    def test_binary_search_product(self):
        store = Store()
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        store.add_product(p2)
        store.add_product(p1)
        store.insertion_sort_products()
        self.assertIs(store.binary_search_product("P200"), p2)
        self.assertIsNone(store.binary_search_product("P999"))
    def test_recursive_catalog_total(self):
        store = Store()
        store.add_product(Product("P100", "Product 1", 10.5))
        store.add_product(Product("P200", "Product 2", 20.25))
        self.assertAlmostEqual(store.recursive_catalog_total(), 30.75)
    def test_calculate_change(self):
        store = Store()
        self.assertEqual(store.calculate_change([1, 5, 10], 12), 3)
        self.assertEqual(store.calculate_change([1, 5, 10], 0), 0)
        self.assertEqual(store.calculate_change([2, 4], 7), -1)
    def test_empty_store(self):
        store = Store()
        self.assertEqual(store.recursive_catalog_total(), 0.0)
        self.assertIsNone(store.binary_search_product("P100"))
    def test_orders_after_sorting(self):
        store = Store()
        customer = Customer("1", "Customer 1")
        p1 = Product("P100", "Product 1", 10.0)
        p2 = Product("P200", "Product 2", 20.0)
        store.add_customer(customer)
        store.add_product(p2)
        store.add_product(p1)
        customer.get_cart().add_product(p2)
        store.insertion_sort_products()
        order = store.checkout("1")
        self.assertIsNotNone(order)
        self.assertTrue(customer.get_cart().is_empty())
        self.assertEqual(order.get_items(), [p2])
        self.assertAlmostEqual(order.calculate_total(), 20.0)
        self.assertIs(store.process_next_order(), order)
        self.assertEqual(order.get_status(), "PROCESSING")
        self.assertEqual(store.get_order_history(), [order])
        self.assertEqual(store.get_order_history(), [order])
        self.assertIsNone(store.process_next_order())
if __name__ == "__main__":
    unittest.main()