from math import log2

def linear_scan(L): 
    """
    Case 0 – None of the cases below apply.
    Case 1 – List is already sorted.
    Case 2 – O(1) unsorted pairs (i.e., L[j] > L[j+1]).
    Use 10 pairs as the upper limit for this case.
    Case 3 – List is reverse sorted."""

    # Base case (sorting an empty list or a list with one element)
    if len(L) <= 1:
        return 1

    unsorted_pairs = 0
    sorted = True
    is_reverse_sorted = True    
    
    for i in range(len(L) - 1):
        if L[i] > L[i + 1]:
            sorted = False
            unsorted_pairs += 1
        if L[i] < L[i + 1]:
            is_reverse_sorted = False

    # going through all elements
    if sorted:
        return 1
    elif is_reverse_sorted:
        return 3
    elif unsorted_pairs <= 10:
        return 2        
    else:
        return 0

def reverse_list(L): 
    """
    Write a function to reverse a list.
    1. swapping the first and last elements,
    2. swapping the second and penultimate elements,
    3. and so on, until the entire list is sorted.
    This should run in O(n) time and in-place (O(1) memory overhead and
    operate on the original list). It does not need to be stable
    """
    left = 0
    right = len(L) - 1

    while left < right:
        L[left], L[right] = L[right], L[left]
        left += 1
        right -= 1

def insertion_sort(L, left, right): 
    """
    O(n) running time when at most O(1) items are unsorted (case 2 above)
    • O(n2) worst case running time
    • This algorithm should be stable and in-place:
    * stable – never swaps the ordering of equal items
    * in-place
    * O(1) memory overhead
    * operates on the original list
    """
    # start from the left + 1 since the first element is sorted
    for i in range(left + 1, right):
        key = L[i]
        j = i - 1

        while j >= left and L[j] > key:
            L[j + 1] = L[j]
            j -= 1

        L[j + 1] = key

def merge_sort(L, left, right):
    """
    Make sure you only sort the specified sublist
    • Switch over to insertion sort of sublists of 20 or fewer items –
    quadratic algorithms actually outperform merge sort and quicksort
    on small lists.
    • This algorithm should have an O(nlogn) running time and sort the
    passed in list object, but it is not truly in-place (you will end
    up using O(n) memory overhead) and does not need to be stable""" 
    if right - left <= 20:
        insertion_sort(L, left, right)
        return

    mid = (left + right) // 2
    merge_sort(L, left, mid)
    merge_sort(L, mid, right)

    # Merge the two sorted halves
    merged = []
    i, j = left, mid
    while i < mid and j < right:
        if L[i] <= L[j]:
            merged.append(L[i])
            i += 1
        else:
            merged.append(L[j])
            j += 1
    merged.extend(L[i:mid])
    merged.extend(L[j:right])

    L[left:right] = merged

def quick_sort(L, left=0, right=None, depth=0): 
    if right is None:
        right = len(L)
    if right - left <= 1:
        return

    max_depth = int(3 * (log2(len(L)) + 1))
    if depth > max_depth:
        merge_sort(L, left, right)
        return

    pivot = partition(L, left, right)
    quick_sort(L, left, pivot, depth + 1)
    quick_sort(L, pivot + 1, right, depth + 1)

def partition(L, left, right):
    pivot = L[right - 1]
    i = left
    for j in range(left, right - 1):
        if L[j] <= pivot:
            L[i], L[j] = L[j], L[i]
            i += 1
    L[i], L[right - 1] = L[right - 1], L[i]
    return i

def magic_sort(L):
    """• Call linear_scan() to detect any special cases
        • If linear_scan() return 1, 2, or 3, handle the edge case
        appropriately (immediately return or call the appropriate linear
        solution)
        • If linear_scan() returns 0, call quicksort(L,left=0,right=len(L))
        magic_sort(L) should sort L and should not return anything:
"""
    case = linear_scan(L)

    if case == 1:
        return
    elif case == 2:
        insertion_sort(L, 0, len(L))
        return
    elif case == 3:
        reverse_list(L)
        return

    quick_sort(L, 0, len(L))




