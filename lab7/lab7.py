#Task # 1. Read lab manual for details.
def sort_matrix_by_row(matrix):
    new_lst = []
        # Use selection sort to solve this problem,
    # return new_lst.
    # Use selection sort to sort each row
    for i in range(len(matrix)):
        row = matrix[i][:]
        for j in range(len(row)):
            min_idx = j
            for k in range(j + 1, len(row)):
                if row[k] < row[min_idx]:
                    min_idx = k
            row[j], row[min_idx] = row[min_idx], row[j]
        new_lst.append(row)
    return new_lst

print(sort_matrix_by_row([[5, 8, 1], [6, 7, 3], [5, 4, 9]]))

#Task # 2. Read lab manual for details.
# We have the following rectangles records in a list of dictionaries.
rectangles = [{ "ID": "Rect1", "Length": 40, "Breadth": 25, "Color": "red"  },
             { "ID": "Rect2", "Length": 30, "Breadth": 20, "Color": "blue" },
             { "ID": "Rect3", "Length": 70, "Breadth": 45, "Color": "green"},
             { "ID": "Rect4", "Length": 20, "Breadth": 10, "Color": "purple"}
             ]
# Using insertion sort to solve this problem.
# sort by title.
def sort_rectangles(title):
    for i in range(1, len(rectangles)):
        key = rectangles[i]
        j = i - 1
        while j >= 0 and key[title] < rectangles[j][title]:
            rectangles[j + 1] = rectangles[j] 
            j -= 1
        rectangles[j + 1] = key
    # return rectangles.
    return rectangles

# (example 2)
print(sort_rectangles("Length"))