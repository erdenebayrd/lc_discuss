# https://leetcode.com/discuss/post/6734621/

# PROBLEM
#
# A grid of 0s and 1s holds at most one block of 1s, and that block is a square. Every other cell is
# 0.
# Return [side, row, col] where (row, col) is the top-left cell of the square, or [0, -1, -1] if there
# are no 1s.
# Example: [[0,0,0,0],[0,1,1,0],[0,1,1,0],[0,0,0,0]] -> [2, 1, 1].
#
# Added by the app (not the interviewer's words)
# - The grid is not empty.
# - The input is always valid (one square or none).
#
# Examples from the app's tests
# solve([[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]) → [2, 1, 1]
# solve([[0, 0], [0, 0]]) → [0, -1, -1]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n * m), where n is the number of rows and m is the number of columns | Space:
# O(1)
# Best answer: no | Interview: ok
# It finds the top-left 1 first, then gets the right side length, and it also handles a grid with no
# 1s.
# The slow part is the search for the first 1: it looks at cells one by one, even when the square is
# big.
# The names are clear, the code is short, and the side length is found in a fast way. But the main
# search is still the simple slow one, and the empty grid check is not needed.

def solve(g):
    if not g:
        return [0, -1, -1]

    rows = len(g)
    cols = len(g[0])

    def side_length(row: int, col: int) -> int:
        low, high = 0, min(rows - row, cols - col) + 1
        while low + 1 < high:
            mid = (low + high) // 2
            if g[row][col + mid - 1] == 1:
                low = mid
            else:
                high = mid
        return low

    for row in range(rows):
        for col in range(cols):
            if g[row][col] == 1:
                return [side_length(row, col), row, col]

    return [0, -1, -1]
