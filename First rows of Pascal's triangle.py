# https://prachub.com/interview-questions/generate-the-first-rows-of-pascal-coefficients

# PROBLEM
#
# Return the first n rows of Pascal's triangle. Row 0 is [1]. Each row starts and ends with 1, and
# every other value is the sum of the two values just above it in the row before.
# Examples: n = 5 -> [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]. n = 1 -> [[1]]. n = 0 ->
# [].
#
# Added by the app (not the interviewer's words)
# - Range of n? 0 to 30.
#
# Examples from the app's tests
# solve(5) → [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
# solve(1) → [[1]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n^2) | Space: O(n^2)
# Best answer: yes | Interview: ok
# It gives the right rows for every n from 0 to 30, and n = 0 is handled too.
# The answer itself has about n * n / 2 numbers, and the code does a small, fixed amount of work for
# each one.
# The code is right and easy to follow, and it takes care of n = 0. The two range checks make the
# inner loop hard to read; you could start each row with 1s and fill in only the middle, and give
# result[i - 1] a name like prev.

def solve(n):
    if n == 0:
        return []

    result = []
    for i in range(n):
        result.append([0] * (i + 1))

    result[0][0] = 1
    for i in range(1, n):
        for j in range(len(result[i])):
            if 0 <= j - 1 < len(result[i - 1]):
                result[i][j] += result[i - 1][j - 1]
            if 0 <= j < len(result[i - 1]):
                result[i][j] += result[i - 1][j]
    return result


# FOLLOW-UP 1
#
# Return only row n, using O(n) memory.
#
# Added by the app (not the interviewer's words)
# Row 0 is [1]. n can be up to 700 in the tests, so the values get very large.
#
# Examples from the app's tests
# follow_up_1(4) → [1, 4, 6, 4, 1]
# follow_up_1(2) → [1, 2, 1]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n^2) | Space: O(n)
# Best answer: no | Interview: ok
# It gives the right row for every valid n, and n = 0 works too.
# Memory use is good, but it is slow because it builds every row before row n; think about whether you
# need them all.
# The names are clear, and it keeps only two rows at a time, which is good. Some checks are not
# needed, like "0 <= j" and the special case for n = 0, so the code could be shorter.

def follow_up_1(n):
    if n == 0:
        return [1]
    prev = [1]
    for i in range(1, n + 1):
        current = [0] * (i + 1)
        for j in range(len(current)):
            if 0 <= j - 1 < len(prev):
                current[j] += prev[j - 1]
            if 0 <= j < len(prev):
                current[j] += prev[j]
        prev = current
    return prev
