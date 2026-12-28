# https://leetcode.com/discuss/post/232999/

# PROBLEM
#
# Start with n. Replace it with the sum of the squares of its digits, again and again. n is happy if
# this reaches 1. Return True if n is happy, False if it loops forever without reaching 1.
# Example: 19 -> True (1+81=82, 64+4=68, 36+64=100, 1).
#
# Added by the app (not the interviewer's words)
# - Is n positive? Yes, up to 2^31 - 1.
# - Can I store seen values? Yes, but try O(1) extra space too.
#
# Examples from the app's tests
# solve(19) → true
# solve(2) → false
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(log n) | Space: O(log n)
# Best answer: yes | Interview: strong
# It gives the right answer for every valid n, and it always stops, because the fast walker must meet
# the slow one or reach 1.
# The time is the best possible, since you must read each digit of n at least once; only the small
# text copy of the digits uses a bit of extra space.
# The idea is great and the names tortoise and hare are clear. Small fixes: do not name a function
# "next" (Python already has one), drop the list() call you do not need, and avoid checking for 1 in
# two places.

def solve(n):
    def next(value: int) -> int:
        next_value = 0
        for digit in list(str(value)):
            digit = int(digit)
            next_value += digit * digit
        return next_value

    tortoise = n
    hare = next(n)

    if tortoise == 1 or hare == 1:
        return True

    while tortoise != hare:
        tortoise = next(tortoise)
        hare = next(next(hare))
        if tortoise == 1 or hare == 1:
            return True
    return False


# FOLLOW-UP 1
#
# Do it with O(1) extra memory.
#
# Added by the app (not the interviewer's words)
# The input and the answer are the same as in the main question. Use only O(1) extra memory.
#
# Examples from the app's tests
# follow_up_1(19) → true
# follow_up_1(2) → false
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(log n) | Space: O(1)
# Best answer: yes | Interview: ok
# It gives the right answer for all valid n, and n = 1 works too.
# It does not store seen numbers, and the short list of digits it makes has at most 10 items, so the
# extra memory stays small and fixed.
# The idea is strong, and the names tortoise and hare are clear. But the name "next" hides a built-in
# Python function, the check for 1 is written twice, and turning the number into text and then a list
# is extra work.

def follow_up_1(n):
    return solve(n)
