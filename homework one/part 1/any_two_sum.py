# grading critereia for reference
# ----------------------------------
# every function should have a docstring
# code is well commented
# consistent variable naming conventions
# run time is o(1) for each function
# every function has a set of omprehensive unit tests

def any_two_sum(numbers, total):
    """Return true if two integers in numbers sum to total otherwise false"""
    seen = set() #Keeps track of numbers already looked at
    for num in numbers: 
        comp = total - num
        if comp in seen:
            return True
        seen.add(num)
    return False

# example usage
result_example = any_two_sum([1, 3, 4, 5], 7)
print("Example usage:",result_example)
# expected output: True because 3 + 4 = 7

result_example1 = any_two_sum([1,3,4,5],2)
print("Example usage:",result_example1)
# expected output: False because no two numbers add up to 2


result1 = any_two_sum([1, 2, 3, 4], 9)
print(result1)  
# expected output: False because no two numbers add up to 9

result = any_two_sum([10, 15, 2, 7], 17)
print(result)
# expected output: True because 15 + 2 = 17
