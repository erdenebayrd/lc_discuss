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
# Best answer: yes | Interview: ok
# It checks every pair against pairs with the same sum, and makes sure all four places are different.
# It matches the best known big O, as the inner loop stays short once four equal numbers are ruled
# out, but it saves all pairs before it looks for an answer, which is extra work.
# The logic is right, and the check for four equal numbers is smart, but a short comment should say
# why it is there. The name "dict" hides a built-in Python name, the import of defaultdict is not
# shown, and the same pair loop is written twice.

def solve(A):
    n = len(A)
    dict = defaultdict(set)
    pos = defaultdict(list)
    for i in range(n):
        pos[A[i]].append(i)
        if len(pos[A[i]]) == 4:
            return pos[A[i]]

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
