# https://leetcode.com/discuss/post/1349302/

# PROBLEM
#
# Given an r × c grid and a word of length n, check if the word fits. It may use empty cells (" ") but not "#"; it must not change letters already there; it goes left to right or top to bottom in one row or column; and the slot must be exact: no empty cell and no other letter right before or after the word ("#" or the edge is fine). Examples: rows ["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "] with "abc" → true (a and b go above the c in the middle column); a 2 × 2 grid of empty cells with "a" → false.
#
# Added by the app (not the interviewer's words)
# - Cells are " ", "#" or a small letter.
# - Only left-to-right and top-to-bottom (the follow-up asks about the other directions).
# - The word is non-empty.
# - solve(grid, word): return true or false.
#
# Examples from the app's tests
# solve([["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], "abc") → true
# solve([[" ", " "], [" ", " "]], "a") → false
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(r * c) | Space: O(1)
# Best answer: yes | Interview: ok
# It checks both ends and each letter, and the jump after a failed try is safe because no good slot
# can start in the part it skips.
# It reads each cell only a few times, and in the worst case any solution must look at about all the
# cells.
# The edge cases are good and it stops early, but the row and column parts are almost the same code
# written twice. The name "number" is not clear, and the jump of n + 1 needs a short comment to say
# why it is safe.

def solve(grid, word):
    if not grid:
        return False

    rows = len(grid)
    cols = len(grid[0])
    n = len(word)
    if n > rows and n > cols:
        return False

    def check(number: int, is_row: bool) -> bool:
        if is_row:
            col = 0
            while col + n - 1 < cols:
                if (col - 1 < 0 or grid[number][col - 1] == "#") and (col + n == cols or grid[number][col + n] == '#'): 
                    for i in range(n):
                        if grid[number][col + i] != " " and grid[number][col + i] != word[i]:
                            break
                    else:
                        return True
                    col = col + n + 1
                else:
                    col += 1

            return False
        row = 0
        while row + n - 1 < rows:
            if (row - 1 < 0 or grid[row - 1][number] == "#") and (row + n == rows or grid[row + n][number] == '#'):
                for i in range(n):
                    if grid[row + i][number] != " " and grid[row + i][number] != word[i]:
                        break
                else:
                    return True
                row = row + n + 1
            else:
                row += 1

        return False

    if n <= rows:
        for col in range(cols):
            if check(col, False):
                return True

    if n <= cols:
        for row in range(rows):
            if check(row, True):
                return True

    return False


# FOLLOW-UP 1
#
# Words may also go right to left and bottom to top.
#
# Added by the app (not the interviewer's words)
# Words may now also go right to left or bottom to top. Return True if the word fits anywhere.
#
# Examples from the app's tests
# follow_up_1([["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], "cba") → true
# follow_up_1([["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], "abc") → true
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(r × c) | Space: O(n)
# Best answer: yes | Interview: ok
# It tries the word both ways, and the check for an exact slot is right, even when it skips ahead.
# It is as fast as the best way: it looks at each cell only a few times, and it only stores one
# flipped copy of the word.
# The follow-up is one short, clear line that reuses solve well. But the code it calls has almost the
# same loop twice, once for rows and once for columns, so it is long and harder to read.

def follow_up_1(grid, word):
    return solve(grid, word[::-1]) or solve(grid, word)
