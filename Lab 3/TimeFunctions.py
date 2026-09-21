import time
def time_function(func, args, n_trials = 10):
    """Returns number of seconds to run func with args"""
    best_time = 0
    for t in range(n_trials):
        start = time.time()
        func(args)
        full_time = time.time()-start
        if full_time < best_time or best_time == 0:
            best_time = full_time
    return(best_time)
def time_function_flexible(f, args, n_trials = 10):
    """Middle parameters is a tuple to unpack"""
    best_time = 0
    for t in range(n_trials):
        start = time.time()
        f(*args)
        full_time = time.time()-start
        if full_time < best_time or best_time == 0:
            best_time = full_time
    return(best_time)

if __name__ == '__main__':
    # Some tests to see if time_function works
    def test_func(L):
        for item in L:
            item *= 2

    L1 = [i for i in range(10**5)]
    t1 = time_function(test_func, L1)

    L2 = [i for i in range(10**6)] # should be 10x slower to operate on every item
    t2 = time_function(test_func, L2)

    L3 = [i for i in range(10**5)]
    t3 = time_function_flexible(test_func, (L3,))
    
    L4 = [i for i in range(10**6)] # should be 10x slower to operate on every item
    t4 = time_function_flexible(test_func, (L4,))

    print("t(L1) = {:.3g} ms".format(t1*1000))
    print("t(L2) = {:.3g} ms".format(t2*1000))
    print("t(L3) = {:.3g} ms".format(t3*1000))
    print("t(L4) = {:.3g} ms".format(t4*1000))