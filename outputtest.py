def find_min_max(seq):
    if len(seq) == 1:
        return seq[0], seq[0]
    
    mid = len(seq) // 2
    left_min, left_max = find_min_max(seq[:mid])
    right_min, right_max = find_min_max(seq[mid:])
    
    return min(left_min, right_min), max(left_max, right_max)

# nums = [5, 2, 8, 1, 9, 3]

def abc(k):
    if k == 0:
        return 1
    else:
        return abc(k - 1) + k
# print(abc(3))  
# output is 7
# worst case time complexity o(n)

def test(k, j):
    if j == 6:
        return k
    else:
        return test(j - 1, k+j)
# print(test(3, 2))

def sum(k):
    print(":(")
    if k > 1:
        return sum (k-3)+(k//2)
    return 0

# print(sum(6))
# output is 4
# runtime is O(n)

#second page
def bs(a, item):
    if len(a) == 0:
        return False
    else:
        m = len(a) // 2
        if a[m] == item:
            print(m)
            return True
        else: 
            if item < a[m]:
                return bs(a[:m], item)
            else:
                return bs(a[m+1:], item)
            
a_list = [0, 1, 2, 3, 8, 13, 17, 19, 32, 42]
print(bs(a_list, 13))
# output is true
# worst case time complexity of the binary search is O(log n)


