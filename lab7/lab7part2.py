def remove_duplicates(n):
    seen = set()
    unique = []
    for item in n:
        if item not in seen:
            seen.add(item)
            unique.append(item)
    return unique

print(remove_duplicates([1, 2, 2, 3, 4, 4, 5])) 
 # Output: [1, 2, 3, 4, 5]

def partition(L, i, j):
    pivot_index = ((i + j) * 37) % (j - i) + i
    L[pivot_index], L[j - 1] = L[j - 1], L[pivot_index]
    pivot = j - 1
    j = pivot - 1

    while i < j:
        while L[i] < L[pivot]:
            i = i + 1
        while i < j and L[j] >= L[pivot]:
            j = j - 1
        if i < j:
            L[i], L[j] = L[j], L[i]

    if L[i] >= L[pivot]:
        L[pivot], L[i] = L[i], L[pivot]
    return i

def quicksort(L, left, right):
    if right - left <= 1:
        return
    pivot = partition(L, left, right)
    quicksort(L, left, pivot)
    quicksort(L, pivot + 1, right)
    return L

# Example test
L = [4, 2, 7, 9, 1, 5, 3, 6, 8]
print(quicksort(L, 0, len(L)))
