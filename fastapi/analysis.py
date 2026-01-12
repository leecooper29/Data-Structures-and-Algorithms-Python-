def f00l(L):
    newList = []
    for i in L:
        if i % 2 == 0:
            newList.append(i)
    return newList

def sum_calc(k):
    total = 0
    i = 1
    while i < k + 1:
        total += i
    return total

print(sum_calc(3))
print(sum_calc(6))
print(sum_calc(100))
