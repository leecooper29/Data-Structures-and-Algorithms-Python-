def minimum_substring(input_string, to_match):
    """
    Finds the minimum substring of input_string that contains all characters in to_match.
    """
    n = len(input_string)
    m = len(to_match)
    if m > n:
        return ""
    p_count = {}
    w_count = {}
    for char in to_match:
        p_count[char] = p_count.get(char, 0) + 1
    for i in range(m):
        char = input_string[i]
        w_count[char] = w_count.get(char, 0) + 1
    matches = 0
    for char in p_count:
        if p_count[char] == w_count.get(char, 0):
            matches += 1
    for i in range(m, n):
        if matches == len(p_count):
            return input_string[i - m:i]
        right_char = input_string[i]
        w_count[right_char] = w_count.get(right_char, 0) + 1
        if w_count[right_char] == p_count.get(right_char, 0):
            matches += 1
        elif w_count[right_char] - 1 == p_count.get(right_char, 0):
            matches -= 1
    return input_string[i - m:i]
# time complexity: o(n)


result = minimum_substring("abcdef", "cab")
print("The result is:", result)

result1 = minimum_substring("keyboard", "boy")
print("The result is:", result1)