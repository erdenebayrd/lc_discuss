# https://leetcode.com/discuss/post/1076386/

# PROBLEM
#
# Read s from left to right. Return the first letter whose second copy you reach before any other
# letter's second copy, or '' if no letter repeats.
# Example: 'abcba' -> 'b'.
#
# Added by the app (not the interviewer's words)
# - Is case important? Yes, 'a' and 'A' differ.
# - Size? Up to 10^6.
#
# Examples from the app's tests
# solve("abcba") → "b"
# solve("abc") → ""
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(k), where k is the number of different letters (at most n)
# Best answer: yes | Interview: strong
# It stops at the first second copy, and it gives '' for an empty string or when no letter repeats.
# It reads each letter at most once, and no way can be faster in the worst case, since you may need to
# see every letter.
# The code is short and clear, and 'seen' is a good name. It stops early and needs no extra code for
# an empty string.

def solve(s):
    seen = set()
    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)
    return ""


# FOLLOW-UP 1
#
# Return the first letter (by its first place) that comes again anywhere later.
#
# Added by the app (not the interviewer's words)
# Return '' if no letter comes twice.
#
# Examples from the app's tests
# follow_up_1("abcba") → "a"
# follow_up_1("xyzzy") → "y"
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(k), where k is the number of different letters (at most n)
# Best answer: yes | Interview: strong
# It goes from the end to the start, so the last match it saves is the earliest letter that comes
# again; empty text and no repeats both give ''.
# It reads the text only once and keeps only the different letters, so it is as good as the best known
# way.
# The code is short, the names are clear, and the edge cases work with no extra checks. One short
# comment on why it goes from the end would help the reader.

def follow_up_1(s):
    n = len(s)
    seen = set()
    result = ""
    for i in range(n - 1, -1, -1):
        ch = s[i]
        if ch in seen:
            result = ch
        seen.add(ch)
    return result
