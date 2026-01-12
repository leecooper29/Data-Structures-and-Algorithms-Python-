import random

def div_by_2_():
    n = int(input("Enter a positive integer greater than 2: "))
    if n <= 2:
        raise ValueError("Input must be a positive integer greater than 2.")
    
    count = 0
    # as long as n is greater than or equal to 2, keep dividing by 2
    while n >= 2:
        n = n / 2
        count += 1
    return count

result = div_by_2_()
print("Number of divisions:", result)

# compare to others solutions
def bday_paradox_(experiments=20):
    print("Shared birthdays and their Probabilities.")
    # start, end, step quiz
    for i in range(5, 41, 5):
        shared_count = 0

        for _ in range(experiments):
            birthdays = [random.randint(1, 365) for i in range(i)]
            if len(birthdays) != len(set(birthdays)):
                shared_count += 1

        probability = shared_count / experiments
        print(f"{i:3} | {shared_count:14} | {probability:.2%}")

print(bday_paradox_())

def word_counter(filename: str) -> dict:
    with open(filename, "r") as file:
        word_count = {}
        for line in file:
            word = line.strip()
            if word:
                word_count[word] = word_count.get(word, 0) + 1

    for word, count in sorted(word_count.items()):
        print(f"{word}: {count}")
    return word_count


def correct_arithmetic():
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        c = int(input("Enter third number: "))

        add_case = a + b == c
        subtract_case = a == b - c
        multiply_case = a * b == c

        print(f'{a} + {b} = {c} -> {add_case}')
        print(f'{a} - {b} = {c} -> {subtract_case}')
        print(f'{a} * {b} = {c} -> {multiply_case}')

print(correct_arithmetic())