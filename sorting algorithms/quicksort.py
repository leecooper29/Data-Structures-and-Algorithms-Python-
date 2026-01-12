# quick sort
# time o(nlogn), 
# worst case is o(n^2)

E = [-5, -12, -4, 9, 0, -2, -1, 2, 4]

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    p = arr[-1]

    L = [x for x in arr[:-1] if x <= p]
    R = [x for x in arr[:-1] if x > p]

    L = quick_sort(L)
    R = quick_sort(R)

    return L + [p] + R

print(quick_sort(E))