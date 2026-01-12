# ask the ta about importing time
import time

def time_function(f, x, n_trials=10):
    """Times function f with input x over n_trials, returns minimum time."""
    min_time = float('inf')
    for _ in range(n_trials):
        start = time.time()
        f(x)
        end = time.time()
        elapsedtime = end - start
        if elapsedtime < min_time:
            min_time = elapsedtime
    return min_time

def time_function_flexible(f, args, n_trials=10):
    """Times function f with arguments in tuple args over n_trials, returns minimum time."""
    min_time = float('inf')
    for _ in range(n_trials):
        start = time.time()
        f(*args) 
        end = time.time()
        elapsedtime = end - start
        if elapsedtime < min_time:
            min_time = elapsedtime
    return min_time

def bar(p1, p2, p3, p4):
    return p1 + p2 + p3 + p4

if __name__ == '__main__':
    def test_func(L):
        for item in L:
            item *= 2

    L1 = [i for i in range(10**5)]
    t1 = time_function(test_func, L1)

    L2 = [i for i in range(10**6)]
    t2 = time_function_flexible(test_func, (L2,)) 

    t_bar = time_function_flexible(bar, (1, 2, 3, 4))  
                    
    print("t(L1) = {:.3g} ms".format(t1 * 1000))
    print("t(L2) = {:.3g} ms".format(t2 * 1000))
    print("t(bar) = {:.3g} ms".format(t_bar * 1000))
    
