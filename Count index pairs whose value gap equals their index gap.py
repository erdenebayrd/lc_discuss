# https://leetcode.com/discuss/post/2293724/

# PROBLEM
#
# Given an array a, count pairs of indices j < i with |a[i] - a[j]| = i - j.
# Example: a = [1,2,3,2] -> 4. The pairs are (0,1), (0,2), (1,2) from a[i] - a[j] = i - j, and (2,3)
# from a[j] - a[i] = i - j.
#
# Added by the app (not the interviewer's words)
# - Values can be negative.
# - Count unordered pairs once (j < i).
# - The answer can be large; use 64-bit integers.
#
# Examples from the app's tests
# solve([1, 2, 3, 2]) → 4
# solve([]) → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# It counts each pair once, and it works for negative numbers, an empty list, and big answers.
# It goes through the list just once, and you must look at each number at least once, so it can't be
# faster in big O.
# The idea is strong and the code is short, but remove the old slow code left in comments and use
# clear names in place of vals1 and vals2. Also show the import line for defaultdict (a dict that
# starts each new key at 0), as the code will not run on its own without it.

def solve(a):
    n = len(a)
    result = 0
    #for j in range(n):
    #    for i in range(j + 1, n):
    #        if abs(a[i] - a[j]) == i - j:
    #            result += 1
    #return result

    vals1 = defaultdict(int)
    vals2 = defaultdict(int)
    for i in range(n):
        result += vals1[a[i] - i]
        result += vals2[a[i] + i]
        vals1[a[i] - i] += 1
        vals2[a[i] + i] += 1
    return result


# FOLLOW-UP 1
#
# Count pairs with a[i] - a[j] = i - j only (no absolute value).
#
# Added by the app (not the interviewer's words)
# Return the number of pairs j < i with a[i] - a[j] = i - j.
#
# Examples from the app's tests
# follow_up_1([1, 2, 3, 2]) → 3
# follow_up_1([5, 1, 7, 3]) → 2
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It counts each pair once and also works for an empty list, one item, and values below zero.
# It goes through the list one time and keeps one table of counts, which is as good as the best known
# way.
# The code is short, clear, and needs no special checks for edge cases. Small fix: work out a[i] - i
# once and give it a name, as it is written two times.

def follow_up_1(a):
    n = len(a)
    result = 0
    count = Counter()
    for i in range(n):
        result += count[a[i] - i]
        count[a[i] - i] += 1
    return result
