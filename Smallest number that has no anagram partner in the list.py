# https://leetcode.com/discuss/post/875332/

# PROBLEM
#
# You get a list of non-negative integers. Two numbers are anagram partners if one's digits can be
# reordered to form the other (for example 123 and 312; 100 and 10 are not, since they have different
# digit counts). Return the smallest number in the list that has no anagram partner anywhere else in
# the list, or -1 if every number has one.
# Example: [123, 312, 45, 54, 7, 900] -> 7.
#
# Added by the app (not the interviewer's words)
# - A number that appears twice is a partner of itself, so it does not qualify (assumed).
# - Numbers have no leading zeros.
#
# Examples from the app's tests
# solve([123, 312, 45, 54, 7, 900]) → 7
# solve([12, 21]) → -1
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n * d log d), where n is how many numbers there are and d is the most digits
# in one number | Space: O(n * d)
# Best answer: yes | Interview: strong
# It works for all valid inputs, including an empty list, repeated numbers and 0, as long as Counter
# is imported (the import line is not shown).
# It goes over the list only two times, and you must look at every number at least once; sorting the
# digits adds very little work because numbers are short.
# The code is simple, the names are clear, and the -1 case is handled. Small fixes: show the Counter
# import, and put the repeated digit-sorting line in a small helper function.

def solve(nums):
    counter = Counter()
    for num in nums:
        digits = tuple(sorted(str(num)))
        counter[digits] += 1

    inf = float('inf')
    result = inf
    for num in nums:
        digits = tuple(sorted(str(num)))
        if counter[digits] == 1:
            result = min(result, num)
    if result == inf:
        result = -1
    return result


# FOLLOW-UP 1
#
# Return all numbers without a partner, sorted.
#
# Added by the app (not the interviewer's words)
# Return every number with no anagram partner, sorted from small to large.
#
# Examples from the app's tests
# follow_up_1([123, 312, 45, 54, 7, 900]) → [7, 900]
# follow_up_1([1, 1]) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n * d log d + n log n), where n is how many numbers there are and d is the
# most digits in one number | Space: O(n * d)
# Best answer: yes | Interview: strong
# It keeps only numbers whose sorted digits show up once, and it also works for an empty list, zero,
# and repeated numbers.
# It works the same way as the best known idea and is just as fast: count the digit groups, keep those
# seen once, then sort.
# The names are clear and the steps are easy to follow. One small flaw: the counting code is copied
# from solve, so a small shared helper function would be cleaner.

def follow_up_1(nums):
    counter = Counter()
    for num in nums:
        digits = tuple(sorted(str(num)))
        counter[digits] += 1

    result = []
    for num in nums:
        digits = tuple(sorted(str(num)))
        if counter[digits] == 1:
            result.append(num)
    return sorted(result)
