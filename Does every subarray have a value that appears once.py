# https://leetcode.com/discuss/post/3965502/

# PROBLEM
#
# Call a sequence good if every contiguous subarray of it has at least one value that appears exactly
# once in that subarray. Given an array, return true if it is good.
# Examples: [1,2,1] -> true. [1,2,1,2] -> false (the whole array has no value that appears once).
# [1,2,3] -> true. [1,2,2,3] -> false ([2,2] has none).
#
# Added by the app (not the interviewer's words)
# - Subarrays are contiguous (assumed; the post says 'subsequence' but its examples only make sense
#   for contiguous parts).
# - A single element is always fine.
#
# Examples from the app's tests
# solve([1, 2, 1]) → true
# solve([1, 2, 1, 2]) → false
#
# CLAUDE'S MEASURE
# Correct: no | Time: O(n^2) | Space: O(n)
# Best answer: no | Interview: ok
# The idea is right, but a list of a few thousand different numbers, like 1 to 5000, makes the
# function call itself too many times, and Python stops with an error.
# The search for a value that appears once always starts at the left, so it is slow when that value is
# near the right end each time.
# The split idea is good and the code is short and easy to read. But "can" is a vague name, "next"
# hides a built-in Python name, plain lists would do in place of defaultdict, and long lists can crash
# it.

def solve(a):
    n = len(a)
    next = defaultdict(int)
    prev = defaultdict(int)
    pos = {}
    for i in range(n):
        value = a[i]
        if value not in pos:
            prev[i] = -1
        else:
            prev[i] = pos[a[i]]

        pos[a[i]] = i

    pos = {}
    for i in range(n - 1, -1, -1):
        value = a[i]
        if value not in pos:
            next[i] = n
        else:
            next[i] = pos[a[i]]

        pos[a[i]] = i

    def can(left: int, right: int) -> bool:
        if left >= right:
            return True

        for i in range(left, right + 1):
            if left <= prev[i] <= right or left <= next[i] <= right:
                continue
            return can(left, i - 1) and can(i + 1, right)

        return False

    return can(0, n - 1)


# Follow-up 1: Return one subarray that breaks the rule if the array is not good.
# If the array is good, return []. If not, return [l, r] of a subarray with no value that
# appears once in it. Any such subarray is accepted.
def follow_up_1(a):
    pass
