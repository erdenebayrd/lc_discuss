# https://leetcode.com/discuss/post/7691552/

# PROBLEM
#
# "You get an array, find if the array can be divided into two equal parts."
#
# Added by the app (not the interviewer's words)
# - Equal means the same sum.
# - The two parts are a non-empty prefix and the rest of the array (in order).
# - Values can be negative.
# - solve(a): return true if it can be done, else false. Both parts must hold at least one number.
#
# Examples from the app's tests
# solve([1, 2, 3, 3, 2, 1]) → true
# solve([1, 2, 3]) → true
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It works for all lists of whole numbers, also with negative numbers, zeros, or just one number.
# You must look at each number at least once, and this code goes over the list only two times.
# The names are clear, the code is short, and the loop stops early so the second part is never empty.
# The odd check is good, but "total % 2" is easier to read than "total & 1".

def solve(a):
    total = sum(a)
    if total & 1:
        return False
    half = total // 2
    current = 0
    n = len(a)
    for i in range(n - 1):
        current += a[i]
        if current == half:
            return True
    return False


# FOLLOW-UP 1
#
# What if you can change at most k numbers, each to any value?
#
# Added by the app (not the interviewer's words)
# Return true if the array can then be cut into a non-empty first part and a non-empty rest with equal
# sums.
#
# Examples from the app's tests
# follow_up_1([1, 2, 3, 3, 2, 1], 0) → true
# follow_up_1([1, 2, 4], 0) → false
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It is right for all lists of whole numbers, also with negative numbers, short lists and k = 0.
# It goes through the list only when k = 0, and answers at once in all other cases.
# The code is short and clear, checks small lists first, and uses solve again. A short note on why the
# last line returns True would make it better.

def follow_up_1(a, k):
    n = len(a)
    if n <= 1:
        return False

    if k == 0:
        return solve(a)
    return True
