def recursive_total_price(products):
    '''returns total price of all products as a float(doesn't use loops)'''
    if len(products) == 0:
        return 0.0
    else:
        return products[0].get_price()+recursive_total_price(products[1:])
def fewest_coins(coins, amount):
    '''returns minimum number(int) of coins using top-down memoization'''
    results = {0: 0}
    return fewest_coins_helper(coins, amount, results)
def fewest_coins_helper(coins, amount, results):
    '''stores results for smaller amounts and returns -1 if change is impossible'''
    if amount in results:
        return results[amount]
    if amount in coins:
        results[amount] = 1
        return 1
    min = -1
    new_coins = [c for c in coins if 0 < c <= amount]
    for c in new_coins:
        num = fewest_coins_helper(coins, amount-c, results)
        if num != -1:
            num += 1
            if min == -1 or num < min:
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
        while j < len(products)-1 and products[j].get_id() > products[j+1].get_id():
            products[j], products[j+1] = products[j+1], products[j]
            j += 1
def binary_search(products, product_id):
    '''searches product list for an id and returns the index or -1 if not found'''
    right, left = len(products), 0
    if len(products) == 0:
        return -1
    if product_id == products[0].get_id():
        return 0
    while right - left > 1:
        mid = (right + left)//2
        if product_id < products[mid].get_id():
            right = mid
        elif product_id > products[mid].get_id():
            left = mid
        elif product_id == products[mid].get_id():
            return mid
    return -1
def merge_sort(products):
    '''sorts product list in place in ascending id order by splitting the list up and merging it back together recursively'''
    l = len(products)
    if l <= 1:
        return products
    m = l//2
    A, B = products[:m], products[m:]
    merge_sort(A)
    merge_sort(B)
    merge(products, A, B)
def quick_sort(products):
    '''sorts product list in place in ascending id order by using a pivot to partition the list recursively'''
    def sort(low, high):
        if low<high:
            p = high
            i = low-1
            for j in range(low, high):
                if products[j] <= products[p]:
                    i += 1
                    products[i], products[j] = products[j], products[i]
            products[i+1], products[high] = products[high], products[i+1]
            p = i+1
            sort(low, p-1)
            sort(p+1, high)
    sort(0, len(products)-1)
def quick_select(products, k):
    '''returns the kth smallest product by id(or None) by partitioning and recursively searching'''
    l, r = 0, len(products)
    while l<r:
        p = partition(products, l, r)
        if k <= p:
            r = p
        elif k == p+1:
            return products[p]
        else:
            l = p+1
    return products[l]
def merge(products, A, B):
    '''used by merge sort as a helper function'''
    i = j = 0
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            products[i+j] = A[i]
            i = i+1
        else:
            products[i+j] = B[j]
            j = j+1
    products[i+j:] = A[i:] + B[j:]
def partition(products, i, j):
    '''used in quick sort and select to as a helper method'''
    p = j-1
    j = p-1
    while i<j:
        while products[i] < products[p]:
            i = i+1
        while i<j and products[j] >= products[p]:
            j = j-1
        if i<j:
            products[i],products[j]=products[j],products[i]
    if products[i] >= products[p]:
        products[p],products[i]=products[i],products[p]
        p = i
    return p