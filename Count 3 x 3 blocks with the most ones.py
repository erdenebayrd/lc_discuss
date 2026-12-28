# https://leetcode.com/discuss/post/6841172/

# PROBLEM
#
# You get an n x m grid of 0s and 1s (n, m >= 3). Look at every 3 x 3 block inside it. Find the
# largest number of ones any block has, and return how many blocks have exactly that many.
# Example: [[1,1,1,0],[1,1,1,0],[1,1,1,1]] -> 1 (the left block has 9 ones; the right one has 7).
#
# Added by the app (not the interviewer's words)
# - Blocks may overlap.
# - solve(g): return the number of blocks.
#
# Examples from the app's tests
# solve([[1, 1, 1, 0], [1, 1, 1, 0], [1, 1, 1, 1]]) → 1
# solve([[0, 0, 0], [0, 0, 0], [0, 0, 0]]) → 1
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n * m) | Space: O(1)
# Best answer: yes | Interview: strong
# It checks every block and counts ties the right way, even when the grid is all zeros.
# Each block needs only 9 reads, and any solution must look at the whole grid, so no big O can be
# better.
# The code is short, easy to read, and uses almost no extra memory. Small fixes: "total" should be
# named "best", since it holds the largest sum, and "curr = 0" on the first line is not needed.

def solve(g):
    rows = len(g)
    cols = len(g[0])
    total = count = curr = 0

    for row in range(2, rows):
        for col in range(2, cols):
            curr = 0
            for i in range(3):
                for j in range(3):
                    curr += g[row - i][col - j]

            if total < curr:
                total = curr
                count = 1
            elif total == curr:
                count += 1
    return count


# Follow-up 1: The block size is k x k instead of 3 x 3.
# Look at every k x k block (k is at most the grid size). Return how many blocks have the
# largest number of ones.
def follow_up_1(g, k):
    if not g:
        return 0

    rows = len(g)
    cols = len(g[0])
    grid = [[0] * cols for _ in range(rows)]
    grid[0][0] = g[0][0]
    for col in range(1, cols):
        grid[0][col] = g[0][col] + grid[0][col - 1]

    for row in range(1, rows):
        grid[row][0] = g[row][0] + grid[row - 1][0]

    for row in range(1, rows):
        for col in range(1, cols):
            grid[row][col] = g[row][col] + grid[row - 1][col] + grid[row][col - 1] - grid[row - 1][col - 1]

    def subsum(row: int, col: int, k) -> int:
        current = grid[row][col]
        if row - k >= 0:
            current -= grid[row - k][col]
        if col - k >= 0:
            current -= grid[row][col - k]
        if row - k >= 0 and col - k >= 0:
            current += grid[row - k][col - k]
        return current

    curr = total = count = 0

    for row in range(k - 1, rows):
        for col in range(k - 1, cols):
            curr = subsum(row, col, k)
            if curr > total:
                total = curr
                count = 1
            elif curr == total:
                count += 1
    return count


# Follow-up 2: Cells change over time (set a cell to 0 or 1) and you must answer after each change.
# changes is a list of [r, c, v]: set cell (r, c) to v (0 or 1). After each change, give
# the answer of the main problem (3 x 3 blocks). Return the list of answers.
def follow_up_2(g, changes):
    result = []
    for r, c, v in changes:
        g[r][c] = v
        result.append(solve(g))
    return result
