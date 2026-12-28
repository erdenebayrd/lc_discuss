# https://leetcode.com/discuss/post/1076386/

# PROBLEM
#
# Return the longest substring of s that starts with the letter 'a' and ends with the letter 'b', or
# '' if there is none.
# Example: 'adrhyhbyhjb' -> 'adrhyhbyhjb'.
#
# Added by the app (not the interviewer's words)
# - Is a single letter enough? No, it must start with 'a' and end with 'b', so length is at least 2.
# - Size? Up to 10^6.
#
# Examples from the app's tests
# solve("adrhyhbyhjb") → "adrhyhbyhjb"
# solve("ba") → ""

def solve(s):
    right = left = -1
    for i in range(len(s)):
        if left == -1 and s[i] == 'a':
            left = i
        if s[i] == 'b':
            right = i
    if left == -1 or right == -1 or left > right:
        return ""
    return s[left: right + 1]


# FOLLOW-UP 1
#
# s is circular: a piece may go on from the end to the start.
#
# Added by the app (not the interviewer's words)
# A piece has at most len(s) letters, so no letter is used twice. If several longest pieces exist,
# return the one that starts first. Return '' if there is no piece.
#
# Examples from the app's tests
# follow_up_1("adrhyhbyhjb") → "adrhyhbyhjb"
# follow_up_1("xbya") → "axb"

def follow_up_1(s):
    n = len(s)
    st = s + s
    right = 0
    index = [-1, -1]
    for i in range(len(st)):
        if st[i] == 'a':
            right = max(i, right)
            while right - i < n and right < len(st):
                length = index[1] - index[0] + 1
                if st[right] == 'b':
                    curr = right - i + 1
                    if curr > length:
                        index = [i, right]
                right += 1
    left, right = index
    if left == -1:
        return ""
    return st[left:right+1]
