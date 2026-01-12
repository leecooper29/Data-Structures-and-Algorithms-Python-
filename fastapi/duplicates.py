def duplicates_1(L):
    n = len(L)
    for i in range(n):
        for j in range(n):
            # if there are duplicates in the list
            if i != j and L[i] == L[j]:
                return True
    # if there are no duplicates in the list
    return False

if __name__ == "__main__":
    L = [1,2,3,4,5,6,7,8]
    assert(not duplicates_1(L))  

    L = [1,2,3,4,1]
    assert(duplicates_1(L))  

print(duplicates_1(L))