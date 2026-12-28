# https://leetcode.com/discuss/post/2122202/

# PROBLEM
#
# Given a string, sort only its lowercase letters. Every other character (capital letters, digits,
# symbols, spaces) stays at its exact position. The lowercase letters fill the lowercase positions in
# sorted order.
# Example: "Test@123 Google" -> "Teeg@123 Gloost".
#
# Added by the app (not the interviewer's words)
# - Only 'a' to 'z' move.
# - Capital letters stay where they are.
# - Assumed: the input is ASCII.
#
# Examples from the app's tests
# solve("Test@123 Google") → "Teeg@123 Gloost"
# solve("") → ""
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, including an empty string and a string with no lowercase letters.
# You must read each character at least once, and your code goes over the string only a few times.
# The steps are clear, and you saw that counting is faster than sorting. To make it cleaner, use a
# better name than "chars", drop the early checks you do not need, and show the import for Counter.

def solve(s):
    if not s:
        return ""

    count = Counter()
    for ch in s:
        if 'a' <= ch <= 'z':
            count[ch] += 1

    if len(count) <= 1:
        return s

    chars = []
    for i in range(26):
        ch = chr(ord('a') + i)
        if ch not in count:
            continue
        chars.append([ch, count[ch]])

    index = 0
    result = list(s)
    for i in range(len(s)):
        ch = result[i]
        if 'a' <= ch <= 'z':
            chars[index][1] -= 1
            ch = chars[index][0]
            if chars[index][1] == 0:
                index += 1
        result[i] = ch
    return "".join(result)


# FOLLOW-UP 1
#
# Do it in O(n) time.
#
# Added by the app (not the interviewer's words)
# Do it in O(n) time: count each lowercase letter, then refill the lowercase spots from 'a' to 'z'.
#
# Examples from the app's tests
# follow_up_1("Test@123 Google") → "Teeg@123 Gloost"
# follow_up_1("") → ""
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, even an empty string or a string with no lowercase letters.
# It counts the letters and then fills the spots in order, so the time grows in step with the length
# of the string, which is the best you can do.
# The steps are clear, and the main answer was already fast enough to use again here. Small fixes:
# reusing "ch" for both the old and new letter is a bit hard to read, and a name like "letter_counts"
# is clearer than "chars".

def follow_up_1(s):
    return solve(s)


# FOLLOW-UP 2
#
# Also sort the capital letters among the capital positions.
#
# Added by the app (not the interviewer's words)
# Also sort the capital letters among the capital positions. Other characters stay where they are.
#
# Examples from the app's tests
# follow_up_2("Test@123 Google") → "Geeg@123 Tloost"
# follow_up_2("") → ""
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# It sorts the small letters, then the capital letters, and all other characters stay in place, even
# when the text is empty or has no letters.
# It is as fast as the best way: it counts the letters and fills them back in, once for small letters
# and once for capitals.
# The code is right, easy to read, and handles edge cases (rare inputs, like empty text). But it is
# almost a full copy of solve with only the letter range changed, so one shared helper (a small
# function used by both) would be cleaner.

def follow_up_2(s):
    s = follow_up_1(s)
    if not s:
        return ""

    count = Counter()
    for ch in s:
        if 'A' <= ch <= 'Z':
            count[ch] += 1

    if len(count) <= 1:
        return s

    chars = []
    for i in range(26):
        ch = chr(ord('A') + i)
        if ch not in count:
            continue
        chars.append([ch, count[ch]])

    index = 0
    result = list(s)
    for i in range(len(s)):
        ch = result[i]
        if 'A' <= ch <= 'Z':
            chars[index][1] -= 1
            ch = chars[index][0]
            if chars[index][1] == 0:
                index += 1
        result[i] = ch
    return "".join(result)
