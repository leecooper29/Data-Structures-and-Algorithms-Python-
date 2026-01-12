#lab0 questions
def is_multiple(n, m):
    if n % m == 0:
        return True
    else:
        return False

print(is_multiple(10, 2))
print(is_multiple(10, 3))

def is_even(k: int) -> bool:
    return (k & 1) == 0

print(is_even(4))

def dist(n):
    s = set(n)
    if len(s) == len(n):
        return True
    else: 
        return False

print(dist([1, 2, 3, 4, 5]))

# What parameters should be sent to the range constructor, to produce a range with values 50, 60, 70, 80?
# range(50, 81, 10)

# What parameters should be sent to the range constructor, to produce a range with values 8, 6, 4, 2, 0, -2, -4, -6, -8?
# range(8, -9, -2)

# sorting algorithm (reverses the order of a list)
def reverse_list(n):
    left = 0
    right = len(n) - 1
    while left < right:
        n[left], n[right] = n[right], n[left]
        left += 1
        right -= 1
    return n

print(reverse_list([1, 2, 3, 4, 5]))

def find_maximum(n):
    max_val = n[0]
    for i in n:
        if i > max_val:
            max_val = i
    return max_val

print(find_maximum([1, 2, 3, 4, 5]))

# will be covering different algorithms over the course of the semester

