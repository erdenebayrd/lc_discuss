# https://leetcode.com/discuss/post/1579659/

# PROBLEM
#
# Return the indexes that copies of k would take if nums were sorted in increasing order, without
# sorting. Return [] if k is not in nums.
# Example: nums = [33, 11, 22, 11, 22, 33, 22], k = 22 -> [2, 3, 4].
#
# Added by the app (not the interviewer's words)
# - Size? Up to 10^6.
# - Can k be missing? Yes.
#
# Examples from the app's tests
# solve([33, 11, 22, 11, 22, 33, 22], 22) → [2, 3, 4]
# solve([1, 2], 5) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: ok
# The places are right for all inputs, but "yield" makes the code hand back a generator (it gives
# values one by one), not a real list, so a strict check like solve(nums, k) == [2, 3, 4] would fail.
# You must look at each number at least once, so O(n) is the best you can do; the first "k not in
# nums" check adds one more pass, but it is still O(n).
# The idea is great and the names are clear, but the task asks for a list, and mixing "return []" with
# "yield" is confusing. Also, ask yourself if you need the first check for a missing k.

def solve(nums, k):
    if k not in nums:
        return []
    lower = 0
    equal = 0
    for num in nums:
        if num < k:
            lower += 1
        if num == k:
            equal += 1

    for i in range(lower, lower + equal):
        yield i


# FOLLOW-UP 1
#
# Now k is not given. Use the value that appears most often; if several do, use the smallest of them.
#
# Added by the app (not the interviewer's words)
# Return [] for an empty list.
#
# Examples from the app's tests
# follow_up_1([33, 11, 22, 11, 22, 33, 22]) → [2, 3, 4]
# follow_up_1([3, 1, 1, 3]) → [0, 1]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid lists: it handles the empty list and picks the smallest value on a tie.
# The big O is as good as it can be, but the code reads the full list again after it has already
# counted everything.
# The code is easy to read, handles the edge cases, and reuses solve well. Small fixes: the "k is
# None" check is never needed, and the import line for Counter is not shown.

def follow_up_1(nums):
    if not nums:
        return []
    count = Counter(nums)
    freq = 0
    k = None
    for value in count:
        if freq == count[value]:
            if k is None or k > value:
                k = value
        elif freq  < count[value]:
            freq = count[value]
            k = value
    return solve(nums, k)
