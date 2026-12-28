# https://www.geeksforgeeks.org/interview-experiences/google-interview-experience-for-sde-1/

# PROBLEM
#
# Return, in order, every value x in nums such that all values before x are smaller than x and all
# values after x are bigger than x. (These are the values binary search could still find in an
# unsorted array, whatever middle it picks.)
# Example: [4,3,1,5,7,6,10] -> [5,10].
# Example: [1,2,3] -> [1,2,3].
# Example: [3,2,1] -> [].
#
# Added by the app (not the interviewer's words)
# - Values are distinct.
#
# Examples from the app's tests
# solve([4, 3, 1, 5, 7, 6, 10]) → [5, 10]
# solve([1, 2, 3]) → [1, 2, 3]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# It checks the left side and the right side of each value, and it handles an empty list, one value,
# and both ends well.
# It goes over the list three times, which is still O(n), and you must look at every value at least
# once.
# The idea is clear and names like curr_max are good, but "count" does not say what it counts. The
# special checks for the first and last items add extra code; try start values that make every item
# follow the same rule.

def solve(nums):
    if not nums:
        return []

    n = len(nums)
    if n == 1:
        return nums

    count = [0] * n
    curr_max = nums[0]
    for i in range(1, n):
        if curr_max < nums[i]:
            count[i] += 1
        curr_max = max(curr_max, nums[i])

    curr_min = nums[-1]
    for i in range(n - 2, -1, -1):
        if nums[i] < curr_min:
            count[i] += 1
        curr_min = min(curr_min, nums[i])

    result = []
    for i in range(n):
        if i == 0 or i == n - 1:
            if count[i] == 1:
                result.append(nums[i])
        else:
            if count[i] == 2:
                result.append(nums[i])
    return result
