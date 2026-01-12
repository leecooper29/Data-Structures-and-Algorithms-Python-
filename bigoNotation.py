"""
Examples of Big-O run time complexities in Python
Each function shows a typical time complexity.
"""

# O(1) - Constant time
def constant_time(items):
    return items[0]  # Just returns the first element

# O(n) - Linear time
def linear_time(items):
    for item in items:
        print(item)

# O(n^2) - Quadratic time
def quadratic_time(items):
    for i in items:
        for j in items:
            print(i, j)

# O(log n) - Logarithmic time (binary search)
def logarithmic_time(sorted_list, target):
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return True
        elif sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False

# O(n log n) - Linearithmic time (merge sort)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result

# O(2^n) - Exponential time (recursive Fibonacci)
def exponential_time(n):
    if n <= 1:
        return n
    return exponential_time(n - 1) + exponential_time(n - 2)

# O(n!) - Factorial time (all permutations)
from itertools import permutations
def factorial_time(items):
    return list(permutations(items))


if __name__ == "__main__":
    nums = [1, 2, 3, 4]

    print("O(1):", constant_time(nums))
    print("O(log n):", logarithmic_time(nums, 3))
    print("O(n):")
    linear_time(nums)
    print("O(n log n):", merge_sort(nums))
    print("O(n^2):")
    quadratic_time(nums[:3])  
    print("O(2^n): Fibonacci(5):", exponential_time(5))
    print("O(n!): permutations of [1,2,3]:", factorial_time([1,2,3]))
