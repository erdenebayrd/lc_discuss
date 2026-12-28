# https://leetcode.com/discuss/post/1058711/

# PROBLEM
#
# grid is a 0/1 matrix. The 1s form solid rectangles; no two rectangles share a side, but they can
# touch at a corner. Return [top, left, bottom, right] for each rectangle, in the order you meet their
# top-left cells reading row by row.
# Example: [[1,1,0],[1,1,0],[0,0,1]] -> [[0,0,1,1],[2,2,2,2]].
#
# Added by the app (not the interviewer's words)
# - Are the blocks always full rectangles? Yes.
# - Can there be no 1s? Yes, return [].
#
# Examples from the app's tests
# solve([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) → [[0, 0, 1, 1], [2, 2, 2, 2]]
# solve([[0, 0], [0, 0]]) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(R * C) | Space: O(R * C)
# Best answer: yes | Interview: ok
# It finds each block once and gives the right corners, as long as deque (a fast queue) is imported,
# since that line is not shown.
# You must look at every cell at least once, so the time can not be better, but the seen set uses
# extra memory you may not need.
# Names are clear and the empty grid is handled. But the down and right steps repeat the same code,
# some checks are not needed, and the search does more than full blocks need.

def solve(grid):
    if not grid:
        return []

    result = []
    rows = len(grid)
    cols = len(grid[0])
    seen = set()

    def visit(row: int, col: int) -> list:
        seen.add((row, col))
        queue = deque()
        queue.append((row, col))
        bottom, right = row, col
        while queue:
            row, col = queue.popleft()
            bottom = max(bottom, row)
            right = max(right, col)
            next_row, next_col = row + 1, col
            if 0 <= next_row < rows and 0 <= next_col < cols and grid[next_row][next_col] == 1 and (next_row, next_col) not in seen:
                queue.append((next_row, next_col))
                seen.add((next_row, next_col))
            next_row, next_col = row, col + 1
            if 0 <= next_row < rows and 0 <= next_col < cols and grid[next_row][next_col] == 1 and (next_row, next_col) not in seen:
                queue.append((next_row, next_col))
                seen.add((next_row, next_col))

        return [bottom, right]


    for row in range(rows):
        for col in range(cols):
            if (row, col) in seen or grid[row][col] == 0:
                continue
            bottom, right = visit(row, col)
            result.append([row, col, bottom, right])
    return result
