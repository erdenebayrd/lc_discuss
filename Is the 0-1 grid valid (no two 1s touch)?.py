# https://leetcode.com/discuss/post/1983107/

# PROBLEM
#
# A grid of 0s and 1s is valid if no two 1s touch, side to side or corner to corner (all 8
# directions). Return true if the grid is valid.
# Example: [[1,0,1,0,1],[0,0,0,0,0],[0,1,0,1,0]] -> true; [[1,1,0]] -> false.
#
# Added by the app (not the interviewer's words)
# - Empty grid? Not given; at least 1 x 1.
# - Do 1s on the far edges wrap around? No.
#
# Examples from the app's tests
# solve([[1, 0, 1, 0, 1], [0, 0, 0, 0, 0], [0, 1, 0, 1, 0]]) → true
# solve([[1, 1, 0]]) → false
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(rows * cols) | Space: O(1)
# Best answer: yes | Interview: strong
# It looks at all 8 cells around each 1 and stays inside the grid, so it works for all valid inputs.
# You must read every cell at least once, and this code does only a small, fixed amount of work per
# cell.
# The names are clear, the steps are easy to follow, and the grid edges are handled well. One small
# thing: each pair of cells can be checked twice, so you could look at fewer sides.

def solve(grid):
    rows = len(grid)
    cols = len(grid[0])
    dirs = []
    for row in range(-1, 2, 1):
        for col in range(-1, 2, 1):
            if row == 0 and col == 0:
                continue
            dirs.append((row, col))

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 0:
                continue
            for delta_row, delta_col in dirs:
                next_row, next_col = row + delta_row, col + delta_col
                if next_row < 0 or next_row >= rows or next_col < 0 or next_col >= cols:
                    continue
                if grid[next_row][next_col] == 1:
                    return False
    return True
