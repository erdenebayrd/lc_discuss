# https://leetcode.com/discuss/post/8639059/google-l5-chances-by-god_coding-d7rw/

# PROBLEM
#
# Given a square 2D grid (matrix), turn it 90 degrees clockwise. Do it in place, using only a fixed
# small amount of extra memory.
#
# Source wording: "a problem related to rotating a 2D matrix by 90 degree in clockwise". The poster
# says the interviewer expected the constant-memory way.
#
# Added by the app (not the interviewer's words)
# - Is the grid always square? Guess: yes.
# - Can I make a new grid? The interviewer wanted it done in place with constant extra memory (from
#   the post).
#
# Examples from the app's tests
# solve([[1,2,3],[4,5,6],[7,8,9]]) → [[7,4,1],[8,5,2],[9,6,3]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n^2), where n is the number of rows | Space: O(1)
# Best answer: yes | Interview: strong
# It works for every square grid, with odd or even size, and also for an empty grid or a grid with one
# cell.
# Almost every cell has to move, so no way can be faster than O(n^2), and this code moves each cell
# only once.
# The code is split into small parts, has mostly clear names, and handles tiny grids. Small fixes: set
# n at the top, before the helpers that use it, and give "swap" a clearer name, since it turns a whole
# ring.

def solve(matrix):
    if len(matrix) <= 1:
        return matrix

    def next_cell(row, col) -> list:
        return [col, n - row - 1]

    def swap(row: int, col: int, length: int) -> None:
        for i in range(length - 1):
            curr_row, curr_col = row, col + i
            curr_value = matrix[curr_row][curr_col]
            for _ in range(4):
                next_row, next_col = next_cell(curr_row, curr_col)
                next_value = matrix[next_row][next_col]
                matrix[next_row][next_col] = curr_value
                curr_row, curr_col = next_row, next_col
                curr_value = next_value


    n = len(matrix)
    for row in range(n // 2):
        swap(row, row, n - row * 2)
    return matrix


# FOLLOW-UP 1
#
# Turn it k times by 90 degrees. k can be negative (to the left) or very large.
#
# Added by the app (not the interviewer's words)
# Turn the square grid k times by 90 degrees: clockwise when k > 0, to the left when k < 0. k can be
# very large. Return the grid.
#
# Examples from the app's tests
# follow_up_1([[1, 2], [3, 4]], 1) → [[3, 1], [4, 2]]
# follow_up_1([[1, 2], [3, 4]], -1) → [[2, 4], [1, 3]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n^2), where n is the number of rows | Space: O(1)
# Best answer: yes | Interview: strong
# It works for all square grids, also empty or 1 by 1 ones, and for k that is zero, negative or very
# large.
# It does at most 3 turns, even for a huge k, and it changes the grid in place with a small, fixed
# amount of extra memory.
# The code is short and clear, and it uses the main answer again in a smart way. The name "swap" is a
# bit off, since it moves a whole ring of cells, and a short note on why "k %= 4" works for negative k
# would help.

def follow_up_1(grid, k):
    k %= 4
    for _ in range(k):
        grid = solve(grid)
    return grid
