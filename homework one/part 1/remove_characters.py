def remove_characters(input_string, to_remove):
    """return a string that is the same as input_string with all characters in to_remove removed"""
    remove_set = set(to_remove)
    result = []
    for char in input_string:  
        if char not in remove_set:
            result.append(char)
    return "".join(result) 

# example test case
new_string = remove_characters('abcd', "c")
print("Example value:",new_string)  

# my test cases
example1 = remove_characters('skateboarding', "eoi")
print("My value:",example1) 
# Expected output: 'skatbardng'

# my test cases
new_string1 = remove_characters('snowboarding', "oi")
print("My value",new_string1)  
# Expected output: 'snwbrandng'

new_string2 = remove_characters('chilling', 'in')
print('my value', new_string2)


