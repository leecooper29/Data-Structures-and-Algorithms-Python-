# find factors of the values in the list
def find_factors(integers):
    # returns a dictionary
    factors = {}
    for n in integers:
        fact_list = []
        # check all numbers in the input list to see if they are factors of n
        for i in integers:
            if n % i == 0:
                fact_list.append(i)
        factors[n] = fact_list
    return factors

# Test the function
nums = [6, 7, 18, 1, 3]
print(find_factors(nums))
