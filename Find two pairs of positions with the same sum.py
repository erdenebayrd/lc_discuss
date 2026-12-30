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
# Correct: yes | Time: O(n^3) | Space: O(n^2)
# Best answer: no | Interview: ok
# It saves every pair and checks that all four places are different, so it does not miss an answer
# (defaultdict must be imported, but that line is not shown).
# When one number repeats many times, the inner loop can read a long list of pairs that all share a
# place, again and again; ask if you need to keep every pair.
# The idea is good and the code is easy to follow. But the name "dict" hides a built-in Python name,
# and the code goes over all pairs two times.

def solve(A):
    n = len(A)
    dict = defaultdict(set)
    for i in range(n):
        for j in range(i + 1, n):
            dict[A[i] + A[j]].add((i, j))
    for i in range(n):
        for j in range(i + 1, n):
            total = A[i] + A[j]
            for k, l in dict[total]:
                if i not in [k, l] and j not in [k, l]:
                    return [i, j, k, l]
    return []
