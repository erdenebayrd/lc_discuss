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
# Correct: yes | Time: O(n) on average | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, such as k = 0, many copies, and an empty list.
# You must look at every number at least once, and this code does only a few quick steps for each one.
# The names are clear, the steps are simple, and k = 0 is handled well. Small fixes: "result = 0" is
# written twice, and the import line for Counter is not shown.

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

    return result


# FOLLOW-UP 1
#
# Return the pairs.
#
# Added by the app (not the interviewer's words)
# Return a list of the pairs [a, b] with b - a = k. Each pair comes once. Sort the list by a.
#
# Examples from the app's tests
# follow_up_1([3, 1, 4, 1, 5], 2) → [[1, 3], [3, 5]]
# follow_up_1([1, 2, 3, 4, 5], 1) → [[1, 2], [2, 3], [3, 4], [4, 5]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(n)
# Best answer: yes | Interview: strong
# It gives each pair once, sorted by a, and it treats k = 0 the right way.
# It is as fast as the best way: one pass with quick lookups, then one sort of the pairs.
# The code is short, clear, and takes care of k = 0 on its own. Small fix: "uniqs" is an odd name, and
# the two sorted returns could be one.

def follow_up_1(numbers, k):
    result = []
    if k == 0:
        count = Counter(numbers)
        for value in count:
            if count[value] >= 2:
                result.append([value, value])
        return sorted(result)

    uniqs = set(numbers)
    for value in uniqs:
        if value - k in uniqs:
            result.append([value - k, value])

    return sorted(result)
