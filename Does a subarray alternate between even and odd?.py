# https://leetcode.com/discuss/post/7701662/

# PROBLEM
#
# Range queries that ask if a subarray strictly alternates between even and odd.
#
# Added by the app (not the interviewer's words)
# - The post has only this one line. All lines here are ours.
# - solve(a, queries): a is the array, and each query is [l, r]. Places count from 0, and both ends
#   belong to the subarray.
# - Return true or false for each query. True means: no two neighbours are both even or both odd.
# - A subarray with one number is always true.
#
# Examples from the app's tests
# solve([1, 2, 3, 4, 6, 7], [[0, 3], [2, 4], [4, 5], [1, 1], [0, 5]]) → [true, false, true, true, false]
# solve([2], [[0, 0]]) → [true]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + q), where n is the array size and q is the number of queries | Space:
# O(n), plus O(q) for the answer list
# Best answer: yes | Interview: strong
# It counts the neighbour pairs that differ, and this count is right for every valid query, also with
# negative numbers.
# You go through the array once, and then each query takes a fixed small time, so it can't be faster
# in big O.
# The code is short, clear, and handles a subarray with one number. One small fix: "diff" holds a
# running count, so a name like "diff_count" would be clearer.

def solve(a, queries):
    arr = [num & 1 for num in a]
    n = len(a)
    diff = [0] * n
    for i in range(1, n):
        diff[i] = arr[i] ^ arr[i - 1]
        diff[i] += diff[i - 1]

    result = []
    for left, right in queries:
        if left >= right:
            result.append(True)
        else:
            result.append(diff[right] - diff[left] == right - left)
    return result
