def solve_puzzle(board):
    """
    Solves a recursive board puzzle where each tile tells you how many steps
    you can move forward or backward. Returns the optimal path and move count,
    or (None, None) if unsolvable.
    """
    n = len(board)
    if n == 0:
        return None, None
    if n == 1:
        return [0], 0

    def dfs(index, path, visited):
        if index < 0 or index >= n or index in visited:
            return None
        path = path + [index]
        if index == n - 1:
            return path
        visited.add(index)
        step = board[index]
        forward = dfs(index + step, path, visited.copy())
        backward = dfs(index - step, path, visited.copy())
        if forward and backward:
            return forward if len(forward) < len(backward) else backward
        return forward or backward

    result = dfs(0, [], set())
    if result is None:
        return None, None
    return result, len(result) - 1