# https://leetcode.com/discuss/post/1415213/

# PROBLEM
#
# Given an array of integers, find four different positions a, b, c, d with A[a] + A[b] == A[c] +
# A[d]. Return them as [a, b, c, d], or [] if there are none.
# Any valid answer is accepted.
# Example: [9, 22, 6, 5, 2, 3, 1, 2] -> for example [0, 4, 2, 3] (9 + 2 == 6 + 5).
#
# Added by the app (not the interviewer's words)
# - Values fit in 32-bit integers.
# - All four positions must be different.
# - Any valid answer is fine.
#
# Examples from the app's tests
# solve([9, 22, 6, 5, 2, 3, 1, 2]) → [0, 4, 2, 3]
# solve([1, 2, 4, 8]) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n^2) | Space: O(n^2)
# Best answer: yes | Interview: strong
# It works for all valid inputs, even with repeated numbers or fewer than four numbers.
# It looks at each pair at most once, and this is the best known speed for this problem.
# The names are clear, the code is short, and it checks well that all four places are different. The
# note "initial set" is not clear, so say why one saved pair per sum is enough.

def solve(A):
    n = len(A)
    pairs = {}
    for i in range(n):
        for j in range(i + 1, n):
            total = A[i] + A[j]
            if total not in pairs:
                pairs[total] = (i, j) # initial set
            prev_i, prev_j = pairs[total]
            if len({prev_i, prev_j, i, j}) == 4:
                return [prev_i, prev_j, i, j]
    return []
