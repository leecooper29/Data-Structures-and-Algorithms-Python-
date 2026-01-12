def solve_puzzle(board, current_step=0, previous_step=None): 
    """Returns True(False) if a given board is (is not) solveable"""

    if current_step == len(board) - 1:
        return True
    
    if previous_step == None:
        previous_step = [False] * len(board)

    if previous_step[current_step] == True:
        return False
    
    previous_step[current_step] = True

    if solve_puzzle(board, (current_step + board[current_step]) % len(board), previous_step) or solve_puzzle(board, (current_step - board[current_step]) % len(board), previous_step) == True:
        return True 

    return False

print(solve_puzzle([3, 6, 4, 1, 3, 4, 2, 0]))
# this will output : True
print(solve_puzzle([3, 4, 1, 2, 0]))
# This will output: False