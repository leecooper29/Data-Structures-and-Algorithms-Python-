# grading critereia for reference
# ----------------------------------
# every function should have a docstring
# code is well commented
# consistent variable naming conventions
# run time is o(1) for each function
# every function has a set of omprehensive unit tests
def contains_permutation(input_string: str, pattern: str) -> bool:
    """Return true if input string contains a substring that is a permutation of a pattern."""
    
    if len(pattern) == 0:
        return True
    if len(pattern) > len(input_string): #If pattern is longer than input_string a permutation cannot appear 
        return False

    def inc(d, c): #Increases the count for c by 1 creating the key if it wasn't there before
        d[c] = d.get(c, 0) + 1

    def dec(d, c): #Cleans up the dictionary so it doesn't store 0 or negative counts
        if d.get(c, 0) <= 1:
            d.pop(c, None)
        else:
            d[c] = d[c] - 1

    m = len(pattern) #Stores the lenght of the pattern in m
    target = {}
    for c in pattern:
        inc(target, c)

    window = {} #Starts empty and gets filled as the loop runs
    matched = 0                 
    need = len(target)          
    start = 0

    for end, ch in enumerate(input_string): 
        inc(window, ch)
        if ch in target and window[ch] == target[ch]:
            matched += 1

        if end - start + 1 > m: #If the window is too big the left character is removed and moves start right
            left = input_string[start]
            if left in target and window.get(left, 0) == target[left]:
                matched -= 1
            dec(window, left)
            start += 1

        if matched == need and end - start + 1 == m:
            return True
    return False

result = contains_permutation("abcdef", "bay")
print("The result is:", result) 
# expected output: False because "bay" is not a permutation of "abcdef"

result1 = contains_permutation("keyboard", "boy")
print("The result is:", result1)  
# expected output: True because "ybo" is a permutation of "boy"
