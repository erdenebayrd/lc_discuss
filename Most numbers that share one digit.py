# https://prachub.com/coding-questions/find-largest-subset-sharing-a-common-digit-3

# PROBLEM
#
# You get a list of two-digit numbers (10 to 99). Pick as many as you can so that all picked numbers
# contain one shared digit (in either place). Repeated numbers count separately, but a number like 11
# counts once for digit 1. Return the size of the biggest pick.
# Examples: [52, 25, 11, 52, 34, 55] -> 4 (digit 5). [71, 23, 57, 15] -> 2. [11, 33, 55] -> 1.
#
# Added by the app (not the interviewer's words)
# - Size? Up to 100 numbers.
# - Can the list be one number? Yes, the answer is then 1.
#
# Examples from the app's tests
# solve([52, 25, 11, 52, 34, 55]) → 4
# solve([71, 23, 57, 15]) → 2
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It counts each number once for each digit it has, so 11 adds just 1 to digit 1.
# You must look at each number at least once, and this code goes through the list only once.
# The code is short, the names are clear, and the set deals well with numbers like 55. One small fix:
# show the import line for defaultdict (a dict that starts each count at 0), as it is not in the code.

def solve(nums):
    res = 0
    count = defaultdict(int)
    for num in nums:
        for digit in set(str(num)):
            count[digit] += 1
            res = max(res, count[digit])
    return res


# FOLLOW-UP 1
#
# The numbers can have any number of digits.
#
# Added by the app (not the interviewer's words)
# All numbers are 0 or more and are written without zeros at the front.
#
# Examples from the app's tests
# follow_up_1([52, 25, 11, 52, 34, 55]) → 4
# follow_up_1([7, 1207, 33, 70]) → 3
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(D), where D is the total number of digits in all numbers | Space: O(L), where
# L is the number of digits in the longest number (its text copy); the counters need only O(1), as
# there are at most ten
# Best answer: yes | Interview: strong
# It works for all valid inputs, also for 0 and for numbers that repeat a digit, like 5355.
# It reads each digit about once and keeps at most ten counters, so it is as fast as the best known
# idea.
# The code is short and clear, and the set makes each number count once per digit. Small fixes: it is
# a full copy of solve, so it could just call solve, and the import for defaultdict (a dict that
# starts counts at 0) is not shown.

def follow_up_1(numbers):
    res = 0
    count = defaultdict(int)
    for num in numbers:
        for digit in set(str(num)):
            count[digit] += 1
            res = max(res, count[digit])
    return res
