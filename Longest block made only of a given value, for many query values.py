# https://leetcode.com/discuss/post/5499901/

# PROBLEM
#
# Given an array and a list of query keys, return for each key the length of the longest contiguous
# block whose elements all equal that key (0 if the key never appears).
# Example: a = [1,2,2,1,3,4,5,2,3,2,2,2], keys = [1, 2, 3] -> [1, 3, 1].
#
# Added by the app (not the interviewer's words)
# - A block is a contiguous subarray.
# - Keys may not appear at all; answer 0.
# - There can be many queries, so do not rescan per key.
#
# Examples from the app's tests
# solve([1, 2, 2, 1, 3, 4, 5, 2, 3, 2, 2, 2], [1, 2, 3]) → [1, 3, 1]
# solve([], [5]) → [0]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + q), where n is the array size and q is the number of keys | Space: O(d),
# where d is the number of different values in the array (the answer list also takes O(q))
# Best answer: yes | Interview: strong
# It counts every block, also the last one, and gives 0 for keys that are not there.
# You read the array once and each key once, and no way can do less than that.
# The names are clear, the steps are simple, and empty inputs are handled. Small fixes: show the
# import line for defaultdict, and make the last loop shorter.

def solve(a, keys):
    if not keys:
        return []
    if not a:
        return [0] * len(keys)
    longest = defaultdict(int)
    streak = 1
    for i in range(1, len(a)):
        if a[i] == a[i - 1]:
            streak += 1
        else:
            value = a[i - 1]
            longest[value] = max(longest[value], streak)
            streak = 1
    value = a[-1]
    longest[value] = max(longest[value], streak)
    result = []
    for key_val in keys:
        if key_val not in longest:
            result.append(0)
        else:
            result.append(longest[key_val])
    return result
