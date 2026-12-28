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
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# It works for all valid inputs: each pair is found two times, so cutting the count in half gives the
# right answer, and k = 0 is handled on its own.
# You must look at each number at least once, and this code does only a few quick steps per number (on
# average).
# The names are clear and the k = 0 case is handled well. But the code counts each pair two times and
# then halves it, which is extra work, and it sets result = 0 twice.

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
        if value + k in uniq:
            result += 1
    return result // 2
