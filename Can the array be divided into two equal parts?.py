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
