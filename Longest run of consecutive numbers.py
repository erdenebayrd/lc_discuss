# https://leetcode.com/discuss/post/6661377/

# PROBLEM
#
# Given an unsorted list of integers, return the length of the longest set of numbers in it that are
# consecutive (like 4, 5, 6, 7). Do it in O(n).
# Example: [100,4,200,1,3,2] -> 4 (1, 2, 3, 4).
#
# Added by the app (not the interviewer's words)
# - Duplicates may appear; they count once.
#
# Examples from the app's tests
# solve([100, 4, 200, 1, 3, 2]) → 4
# solve([]) → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all lists, even an empty list or one with repeated numbers.
# It counts only from the start of each run, so each number is looked at just a few times, and you
# must read every number at least once.
# The names are clear and the code is short and easy to follow. Two small fixes: you never use the
# counts, so a plain set (a group with no repeats) fits better than Counter, and streak can be set to
# 0 inside the loop, just before you count.

def solve(nums):
    count = Counter(nums)
    result = streak = 0
    for value in count:
        if value - 1 in count:
            continue
        # possible start value is value
        current_value = value
        while current_value in count:
            current_value += 1
            streak += 1
        result = max(result, streak)
        streak = 0
    return result


# FOLLOW-UP 1
#
# Now neighbours may differ by at most d: pick any numbers from the list, sort them, and each next one
# is at most d bigger. Return the longest such set.
#
# Added by the app (not the interviewer's words)
# Return the picked numbers in increasing order. A number that is in the list twice can be picked
# twice. If two sets are equally long, return the one with the smaller numbers. d is 0 or more.
#
# Examples from the app's tests
# follow_up_1([100, 4, 200, 1, 3, 2], 1) → [1, 2, 3, 4]
# follow_up_1([10, 1, 14, 3, 12], 2) → [10, 12, 14]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, also for an empty list, one number, copies, ties and d = 0.
# It sorts once and then walks the list once, so it is as fast as the best known idea here.
# The code is short, the names are mostly clear, and the empty list is handled. Small fixes: "result"
# is never used, so remove it, and "left" and "right" could be named "best_left" and "best_right".

def follow_up_1(nums, d):
    if not nums:
        return []
    sorted_nums = sorted(nums)
    n = len(nums)
    left = right = 0
    streak = 1
    result = []
    for i in range(1, n):
        if sorted_nums[i - 1] + d >= sorted_nums[i]:
            streak += 1
        else:
            streak = 1

        if streak > right - left + 1:
            left, right = i - streak + 1, i
    return sorted_nums[left:right+1]
