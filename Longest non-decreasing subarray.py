# https://leetcode.com/discuss/post/7292976/

# PROBLEM
#
# Given a list of integers, find the length of the longest non-decreasing subarray.
#
# Added by the app (not the interviewer's words)
# - A subarray is a part of the list with no gaps.
# - Non-decreasing means that each number is the same as the one before it, or bigger.
# - Return one number, the length. An empty list gives 0.
#
# Examples from the app's tests
# solve([1, 2, 3, 1, 4, 5]) → 3
# solve([1, 1, 1]) → 3
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It works for all lists, even an empty list, a list with one number, and a best run that ends at the
# last number.
# It goes through the list one time, and you must look at each number at least once, so it can not be
# faster.
# The code is short and easy to read, and it takes care of the empty list and the last run. One small
# tip: "best" is a more clear name than "res".

def solve(a):
    if not a:
        return 0
    streak = 1
    res = 1
    for i in range(1, len(a)):
        if a[i - 1] <= a[i]:
            streak += 1
        else:
            res = max(res, streak)
            streak = 1
    res = max(res, streak)
    return res


# FOLLOW-UP 2
#
# "You are allowed to change one number in the list to any value. Now find the length of the longest
# non-decreasing subarray."
#
# Added by the app (not the interviewer's words)
# You may change at most one number to any value. Return the length of the longest non-decreasing
# subarray after that.
#
# Examples from the app's tests
# follow_up_2([1, 2, 3, 1, 4, 5]) → 6
# follow_up_2([5, 4, 3]) → 2
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all lists, also for an empty list, very short lists, and a change at the first or last
# number.
# It goes over the list only two times, and you must read each number at least once, so it can't be
# much faster.
# The names are clear, the steps are easy to follow, and the first and last numbers are handled well.
# A small fix: the last comment has two notes in one line, so make it one clear note.

def follow_up_2(nums):
    if not nums:
        return 0
    n = len(nums)
    if n <= 2:
        return n

    suffix = [1] * n
    streak = 1
    for i in range(n - 2, -1, -1):
        if nums[i] <= nums[i + 1]:
            streak += 1
        else:
            streak = 1
        suffix[i] = streak

    streak = 1
    result = 1 + suffix[1] # changing the first element
    for i in range(1, n - 1): # change i'th val
        result = max(result, streak + 1) # prefix
        result = max(result, suffix[i + 1] + 1) # suffix
        # combine
        if nums[i - 1] <= nums[i + 1]:
            result = max(result, streak + 1 + suffix[i + 1])
        if nums[i - 1] <= nums[i]:
            streak += 1
        else:
            streak = 1
    result = max(result, streak + 1) # prefix # changing last element
    return result
