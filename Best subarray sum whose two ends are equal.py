# https://leetcode.com/discuss/post/4929501/

# PROBLEM
#
# You get an array of integers nums. Find indices [i, j] with i <= j and nums[i] == nums[j] such that
# nums[i] + ... + nums[j] is as large as possible. Return [i, j] (any best pair if there are ties).
# Example: nums = [1,3,5,6,3,-6,3] -> [1,4] (3 + 5 + 6 + 3 = 17).
#
# Added by the app (not the interviewer's words)
# - i == j is allowed (a single element has equal ends). Requiring i < j is a follow-up.
# - This was the follow-up to plain maximum subarray (Kadane).
# - Return the two indexes (from 0) as [i, j].
#
# Examples from the app's tests
# solve([1, 3, 5, 6, 3, -6, 3]) → [1, 4]
# solve([-1]) → [0, 0]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# For each end, it keeps the best start with the same value, and this also works with negative
# numbers.
# It goes over the list a fixed number of times, and any solution must read each number at least once.
# The idea is good, the helper function is clear, and the empty list is handled. But "dp" is a vague
# name, "prev_index" is used for two things, and the last two loops could be one.

def solve(nums):
    if not nums:
        return []

    n = len(nums)
    prefix = nums[:]
    for i in range(1, n):
        prefix[i] += prefix[i - 1]

    def get_range_sum(left: int, right: int) -> int:
        if left == 0:
            return prefix[right]
        return prefix[right] - prefix[left - 1]

    dp = [i for i in range(n)]
    prev = {}
    for i in range(n):
        value = nums[i]
        if value not in prev:
            prev[value] = i
            continue

        prev_index = prev[value]
        prev_index = dp[prev_index]
        if get_range_sum(prev_index, i) > nums[i]:
            dp[i] = prev_index
        prev[value] = i

    max_value = float('-inf')
    for i in range(n):
        left = dp[i]
        right = i
        max_value = max(max_value, get_range_sum(left, right))

    for i in range(n):
        left = dp[i]
        right = i
        if get_range_sum(left, right) == max_value:
            return [left, right]
