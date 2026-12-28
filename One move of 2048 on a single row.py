# https://leetcode.com/discuss/post/2785652/

# PROBLEM
#
# A row of the game 2048 holds numbers (0 is an empty cell). Swipe left: all tiles slide left; then,
# from left to right, two equal neighbouring tiles merge into one tile with double the value. A tile
# made by a merge cannot merge again in the same move. Return the new row (same length, padded with 0)
# and the score gained (sum of the merged tiles).
# Example: [2,2,2,0] -> [[4,2,0,0], 4]. [2,2,4,4] -> [[4,8,0,0], 12]. [4,0,4,8] -> [[8,8,0,0], 8].
#
# Added by the app (not the interviewer's words)
# - Assumed: the post only says 'a 1D version of 2048'; the standard merge rules are used.
# - Values are powers of 2 or 0.
#
# Examples from the app's tests
# solve([2, 2, 2, 0]) → [[4, 2, 0, 0], 4]
# solve([2, 2, 4, 4]) → [[4, 8, 0, 0], 12]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# It works for all valid rows, even an empty row, a row of all zeros, or a row with one tile.
# You must look at each cell at least once, and this code goes over the row only a few times.
# The steps are clear and the edge cases work, but there is old commented-out code and a list copy you
# do not need. The check after the loop for the last tile is easy to get wrong, so add a short note to
# say why it is there.

def solve(row):
    # time: O(n)
    # space: O(n)
    n = len(row)
    values = []
    for val in row:
        if val == 0:
            continue
        values.append(val)
    score = 0
    next_values = []
    i = 1
    while i < len(values):
        if values[i] == values[i - 1]:
            score += values[i] * 2
            next_values.append(values[i] * 2)
            i += 2
        else:
            next_values.append(values[i - 1])
            i += 1
    if i == len(values):
        next_values.append(values[i - 1])
        # if len(values) == len(next_values):
        #    count -= 1
        #    break
    values = next_values[:]
    next_values = []

    result = [0] * n
    for i in range(len(values)):
        result[i] = values[i]
    return [result, score]


# FOLLOW-UP 1
#
# Swipe right.
#
# Added by the app (not the interviewer's words)
# Swipe right: tiles slide right and equal neighbours merge, starting from the right end. A merged
# tile cannot merge again in the same move. Return [new row, score].
#
# Examples from the app's tests
# follow_up_1([2, 2, 2, 0]) → [[0, 0, 2, 4], 4]
# follow_up_1([2, 2, 4, 4]) → [[0, 0, 4, 8], 12]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid rows, even an empty row, all zeros, or just one tile.
# It goes over the row only a few times, and you must read each cell at least once, so no way is
# faster in big O.
# follow_up_1 is short and clear, and it uses solve again instead of copying code. To make solve
# cleaner, remove the old commented-out lines and the list copy it does not need.

def follow_up_1(row):
    new_row, score = solve(row[::-1])
    new_row = new_row[::-1]
    return [new_row, score]
