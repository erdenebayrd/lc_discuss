# https://leetcode.com/discuss/post/6109344/

# PROBLEM
#
# Given an array of ints, make the values more compact, starting from 1, while keeping the order between the elements. [−4, −30, 5, 7] → [2, 1, 3, 4].
#
# Added by the app (not the interviewer's words)
# - Equal values get the same number.
# - The numbers have no gaps: 1, 2, 3, …
# - Return a new array of the same length.
#
# Examples from the app's tests
# solve([-4, -30, 5, 7]) → [2, 1, 3, 4]
# solve([10, 10, 3]) → [2, 2, 1]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, such as an empty list, equal values and values below zero.
# You must know the order of the values, so one sort is needed, and the rest is just quick steps over
# the list.
# The code is short, clear and easy to follow. One small fix: the name "arr" is used for two different
# things, so give each its own name, like "result" for the answer.

def solve(a):
    if not a:
        return []

    arr = sorted(set(a))
    rank = {}
    for i in range(len(arr)):
        rank[arr[i]] = i + 1

    arr = []
    for value in a:
        arr.append(rank[value])
    return arr


# FOLLOW-UP 1
#
# Now the values arrive one at a time and you must answer each value's rank among the values seen so
# far.
#
# Added by the app (not the interviewer's words)
# For each value, return its rank (from 1) among the different values seen so far, itself included.
# Earlier answers do not change.
#
# Examples from the app's tests
# follow_up_1([-4, -30, 5, 7]) → [1, 1, 3, 4]
# follow_up_1([3, 3, 1, 3]) → [1, 1, 1, 2]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(n)
# Best answer: yes | Interview: strong
# It gives the right rank for every valid input, also for equal values, values below zero and an empty
# list.
# It uses the same idea as the best way: keep the different values in order and find each place with a
# fast search that cuts the list in half each time.
# The code is short and clear, and it needs no special case for an empty list. SortedList is not part
# of plain Python, so be ready to say how it works and what you would do without it; "sl" could also
# have a clearer name.

def follow_up_1(nums):
    from sortedcontainers import SortedList
    sl = SortedList()
    result = []
    for num in nums:
        if num not in sl:
            sl.add(num)
        index = sl.bisect_left(num)
        result.append(index + 1)
    return result
