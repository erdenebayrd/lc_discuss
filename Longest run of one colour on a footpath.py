# https://leetcode.com/discuss/post/6661377/

# PROBLEM
#
# A footpath is a row of blocks, each with a colour (an integer). Given a colour c, return the length
# of the longest run of neighbouring blocks that all have colour c (0 if none).
# Example: colors = [1,1,2,1,1,1,3], c = 1 -> 3.
#
# Examples from the app's tests
# solve([1, 1, 2, 1, 1, 1, 3], 1) → 3
# solve([2, 2], 1) → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It works for all valid inputs, even an empty row or a row with no block of colour c.
# It looks at each block just once, and you can not do better, since you may need to see every block.
# The names are clear and the code is short and easy to read. It handles the edge cases (rare inputs,
# like an empty row) with no extra code.

def solve(colors, c):
    streak = 0
    result = 0
    for color in colors:
        if color == c:
            streak += 1
        else:
            streak = 0
        result = max(result, streak)
    return result


# FOLLOW-UP 1
#
# There are q queries, each with a colour. Answer each one fast.
#
# Added by the app (not the interviewer's words)
# Return a list with one answer for each query.
#
# Examples from the app's tests
# follow_up_1([1, 1, 2, 1, 1, 1, 3], [1, 2, 3, 4]) → [3, 1, 1, 0]
# follow_up_1([], [1]) → [0]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + q) | Space: O(n + q)
# Best answer: yes | Interview: strong
# It gives the right answer for all valid inputs, even an empty path, no queries, or a colour that is
# not there.
# It walks the path once, and then each query is one quick look-up, so it is as fast as the best way.
# The names are clear, the steps are easy to follow, and empty inputs are handled. It could be
# shorter: you only need the length of the run you are in now, so "streaks" can be one number, not a
# map (a table of keys and values).

def follow_up_1(colors, queries):
    if not queries:
        return []
    if not colors:
        return [0] * len(queries)
    streaks = defaultdict(int)
    streaks[colors[0]] = 1
    max_count = defaultdict(int)
    max_count[colors[0]] = 1
    for i in range(1, len(colors)):
        if colors[i] == colors[i - 1]:
            streaks[colors[i]] += 1
        else:
            streaks[colors[i]] = 1
        max_count[colors[i]] = max(max_count[colors[i]], streaks[colors[i]])

    result = []
    for color in queries:
        result.append(max_count[color])
    return result


# FOLLOW-UP 2
#
# You may paint at most m blocks again to make the run of colour c longer. Return the new longest run.
#
# Added by the app (not the interviewer's words)
# Return the longest run of colour c after painting at most m blocks.
#
# Examples from the app's tests
# follow_up_2([1, 1, 2, 1, 1, 1, 3], 1, 1) → 6
# follow_up_2([1, 1, 2, 1, 1, 1, 3], 1, 0) → 3
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It gives the right answer for all valid inputs, even an empty path, m = 0, or a colour that is not
# there.
# Each end of the window (the part of the path we look at) only moves right, so no work is wasted.
# The code is short, clear and easy to follow, and it needs no special checks for edge cases. One
# small fix: the name "count" could say what it counts, like "to_paint".

def follow_up_2(colors, c, m):
    left = 0
    n = len(colors)
    result = count = 0
    for right in range(n):
        if colors[right] != c:
            count += 1
        while count > m:
            if colors[left] != c:
                count -= 1
            left += 1
        result = max(right - left + 1, result)
    return result
