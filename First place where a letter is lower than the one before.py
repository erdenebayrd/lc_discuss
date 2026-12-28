# https://leetcode.com/discuss/post/6428771/

# PROBLEM
#
# Given a string, return the first index where the character is lower than the character before it. Example: "BDDIKXEB" → the index of E.
#
# Added by the app (not the interviewer's words)
# - Return −1 if there is no such place (including the empty string).
# - "Lower" means a smaller character code, so the input may hold other things than capital letters.
# - Equal neighbours do not count.
#
# Examples from the app's tests
# solve("BDDIKXEB") → 6
# solve("") → -1
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: ok
# It gives the right index for all inputs, and gives -1 for an empty string, one letter, or equal
# letters.
# It looks at each letter about once and stops at the first drop, and no way can be faster in the
# worst case.
# The main loop is clear and handles the edge cases (small or odd inputs) well. But the "question"
# input and the "count" part were not asked for, so take them out to keep the code simple.

def solve(s, question="first"):
    n = len(s)
    if question == "first":
        for i in range(1, n):
            if ord(s[i - 1]) > ord(s[i]):
                return i
        return -1
    elif question == "count":
        res = 0
        for i in range(1, n):
            if ord(s[i - 1]) > ord(s[i]):
                res += 1
        return res


# FOLLOW-UP 2
#
# Return the total number of such characters, not only the first.
#
# Added by the app (not the interviewer's words)
# Return how many letters are lower than the letter just before them.
#
# Examples from the app's tests
# follow_up_2("BDDIKXEB") → 2
# follow_up_2("ABC") → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It works for all inputs, also for an empty string, one letter, and equal letters side by side.
# It goes through the string once and keeps only one number, so it is as good as the best idea.
# The code is short, the names are clear, and the edge cases (very small or odd inputs) work with no
# extra checks. Two small points: ord (which gives the letter's code number) is not needed, as Python
# can compare letters directly, and adding a true/false value to a number may need a short word to
# explain it.

def follow_up_2(s):
    n = len(s)
    count = 0
    for i in range(1, n):
        count += (ord(s[i - 1]) > ord(s[i]))
    return count


# FOLLOW-UP 3
#
# What is the smallest number of characters to remove so that the answer to follow-up 2 is zero?
#
# Added by the app (not the interviewer's words)
# Return the smallest number of letters to remove so that no letter is lower than the one before it.
#
# Examples from the app's tests
# follow_up_3("BDDIKXEB") → 2
# follow_up_3("CBA") → 2
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(n)
# Best answer: yes | Interview: ok
# It gives the right count for all strings, also for the empty string and for equal letters.
# It is as fast as the best known idea, because it cuts the search range in half at each step.
# The logic is strong and the edge cases are right. But old code is left in as comments, and the name
# "lis" needs a short note to say what the list holds.

def follow_up_3(s):
    n = len(s)

    #@cache
    #def calc(prev: int, curr: int) -> int:
    #    if curr >= n:
    #        return 0
    #    
    #    res = calc(prev, curr + 1)
    #    if prev == -1 or ord(s[prev]) <= ord(s[curr]):
    #        res = max(res, calc(curr, curr + 1) + 1)
    #    return res

    #longest = calc(-1, 0)
    #return n - longest

    lis = []
    for ch in s:
        if not lis or ord(lis[-1]) <= ord(ch):
            lis.append(ch)
        else:
            low, high = -1, len(lis)
            while low + 1 < high:
                mid = (low + high) // 2
                if ord(lis[mid]) <= ord(ch):
                    low = mid
                else:
                    high = mid
            lis[high] = ch
    return n - len(lis)
