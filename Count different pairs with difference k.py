# https://leetcode.com/discuss/post/6082455/

# PROBLEM
#
# Count the different pairs of values (a, b) in the array with b − a = k (k ≥ 0). A pair counts once
# however many copies there are.
#
# Added by the app (not the interviewer's words)
# - k = 0? Count values that appear at least twice.
# - Negative k? Not given.
#
# Examples from the app's tests
# solve([3, 1, 4, 1, 5], 2) → 2
# solve([1, 2, 3, 4, 5], 1) → 4
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) on average | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, such as k = 0, many copies, and an empty list.
# You must look at every number at least once, and this code does only a few quick steps for each one.
# The names are clear, the steps are simple, and k = 0 is handled well. Small fixes: "result = 0" is
# written twice, and the import line for Counter is not shown.

def solve(a, k):
    result = 0
    if k == 0:
        count = Counter(a)
        for value in count:
            if count[value] >= 2:
                result += 1
        return result

    uniq = set(a)
    result = 0
    for value in uniq:
        if value - k in uniq:
            result += 1

    return result
