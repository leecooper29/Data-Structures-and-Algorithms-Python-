def insertion_sort(a_list):
    for index in range(1, len(a_list)):
        current_value = a_list[index]
        position = index

        while position > 0 and a_list[position-1] > current_value:
            a_list[position] = a_list[position-1]
            position = position - 1

        a_list[position] = current_value

#adapted the algorithm to handle two keys by first sorting only the scores using the original insertion_sort function, without modifying it. "
#Then, I rebuilt the list by matching each sorted score with its coresponding name."

def custom_sort(scores_list, order=True, algorithm="insertion"):
    if algorithm == "insertion":
        scores_list.sort(key=lambda y: (y[0], y[1]))
        tempz = [score for score, name in scores_list]
        # using inserstion sort function that was given
        insertion_sort(tempz)

        sorted_list = []
        for score in tempz:
            for item in scores_list:
                if item[0] == score and item not in sorted_list:
                    sorted_list.append(item)
                    break
        #if not in order sort it in descending order
        if not order:
            sorted_list.reverse()

        scores_list[:] = sorted_list
        return order

# example three usage (insertion)
students = [(55, "Liam"), (95, "Eva"), (55, "Ava"), (95, "Ben"), (95, "Dan")]

print("Ascending order:", custom_sort(students, True, "insertion"), students)
print("Descending order:", custom_sort(students, False, "insertion"), students)

#Problem 2
def reverse_insertion_sort(numbers):
    for i in range(1, len(numbers)):
        current_value = numbers[i]
        position = i

        while position > 0 and numbers[position - 1] < current_value:
            numbers[position] = numbers[position - 1]
            position -= 1

        numbers[position] = current_value

        print(numbers)

# example one usage
numbers = [3, 1, 4, 2]
print("Original numbers:", numbers)
reverse_insertion_sort(numbers)

def selection_sort_with_swaps(arr):
    swap_count = 0
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
            swap_count += 1

    return swap_count

# Example two usage
arr = [7, 4, 2, 3]
print("The original array:", arr)

swaps = selection_sort_with_swaps(arr)
print("Sorted array:", arr)
print(swaps)
