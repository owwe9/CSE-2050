import time
def fib_recursive(n: int):
    if n < 0:
        raise ValueError("Input must be a non-negative integer")
    elif n < 2:
        return n
    else:
        return fib_recursive(n-1) + fib_recursive(n-2)
def fib_memo(n: int, cache=None):
    if cache is None:
        cache = fib_memo_helper()
    if n < 0:
        raise ValueError("Input must be a non-negative integer")
    elif n in cache:
        return cache[n]
    else:
        cache[n] = fib_memo(n-1, cache) + fib_memo(n-2, cache)
        return cache[n]
def fib_memo_helper():
    return {0:0,1:1}
def fib_iter(n: int):
    if n < 0:
        raise ValueError("Input must be a non-negative integer")
    if n < 1:
        return n
    before1 = 0
    before2 = 1
    for _ in range(2,(n+1)):
        temp = before2
        before2 = before1 + before2
        before1 = temp
    return before2
def timing(function, arg):
    start = time.time()
    function(arg)
    total = time.time() - start
    return total
'''
n = 5
func = fib_memo
print(func(n))
print(timing(func, n))
'''