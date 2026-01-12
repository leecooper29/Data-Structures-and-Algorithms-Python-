def find_reverse(words):
    dictionary = {}
    for word in words:
        dictionary[word] = list(word[::-1])
    return dictionary
    
print(find_reverse(["hello", "world", "python"]))
print(find_reverse(['you', 'are', 'already', 'rich']))


    