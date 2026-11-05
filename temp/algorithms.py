def recursive_total_price(products):
    '''returns total price of all products as a float(doesn't use loops)'''
    if len(products) == 0:
        return 0.0
    else:
        return products[0]+recursive_total_price(products[1:])
def fewest_coins(coins, amount):
    '''returns minimun number(int) of coins using top-down memoization'''
    try:
        results == None
    except:
        results = {}
    min = amount
    if amount == 0:
        return 0
    if amount < 0:
        raise ValueError("Not possible")
    if amount in coins:
        results[amount] = 1
        return 1
    if amount in results:
        return results[amount]
    new_coins = [c for c in coins if c <= amount]
    for c in new_coins:
        num = fewest_coins(coins, amount-c) + 1
        if num < min:
            min = num
            results[amount] = min
    return min
def bubble_sort(products):
    '''sorts products in place in ascending order using bubble sort'''
    for i in range(len(products)-1):
        swapped = False
        for j in range(len(products)-1-i):
            if products[j].get_id() > products[j+1].get_id():
                products[j], products[j+1] = products[j+1], products[j]
                swapped = True
        if not swapped:
            break
    return products
def selection_sort(products):
    '''sorts products in place in ascending order using selection sort'''
    for i in range(len(products)-1):
            max = 0
            for j in range(len(products)-i):
                if products[j].get_id() > products[max].get_id():
                    max = j
            if (len(products)-1-i) != max:
                products[len(products)-1-i], products[max] = products[max], products[len(products)-1-i]
def insertion_sort(products):
    '''sorts products in place in ascending order using insertion sort'''
    for i in range(len(products)):
        j = len(products) - 1 - i
        while (j < len(products)) & (products[j].get_id() > products[j+1].get_id()):
            products[j], products[j+1] = products[j+1], products[j]
            j += 1
def binary_search(products, product_id):
    '''searched product list for an id and returns the index or -1 if not found'''
    right, left = len(products), 0
    while right - left > 1:
        if product_id == products[0].get_id():
            return 0
        mid = (right + left)//2
        if product_id < products[mid].get_id():
            right = mid
        elif product_id > products[mid].get_id():
            left = mid
        elif product_id == products[mid].get_id():
            return mid
    return -1
        