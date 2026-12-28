# https://leetcode.com/discuss/post/7567827/

# PROBLEM
#
# You get a string whose letters are sorted. Find every letter that appears more than twice, and
# return its first and last position.
# Return a list of [letter, first index, last index] in the order the letters appear.
#
# Added by the app (not the interviewer's words)
# - 'More than twice' means 3 or more times.
# - Positions are 0-based.
#
# Examples from the app's tests
# solve("aaabccdddd") → [["a", 0, 2], ["d", 6, 9]]
# solve("abc") → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1) extra, not counting the output list
# Best answer: yes | Interview: strong
# It works for all valid inputs, even an empty string or a group of letters at the very end.
# It goes through the string just once, and you must read the letters to know the answer.
# The names left and right are clear, and the last group is handled well. Small fix: the check for a
# long group is written twice, and "right = n" is not needed if you use n directly.

def solve(s):
    n = len(s)
    result = []
    left = 0
    for right in range(n):
        if s[left] != s[right]:
            if right - left > 2:
                result.append([s[left], left, right - 1])
            left = right
    right = n
    if right - left > 2:
        result.append([s[left], left, right - 1])
    return result


# FOLLOW-UP 1
#
# Follow-up: you also get a dictionary. Can you delete some repeated letters so the string becomes a
# dictionary word?
#
# Added by the app (not the interviewer's words)
# You may delete some repeated letters from the sorted string s (a letter can drop to 1 copy but not
# vanish). Return the dictionary words you can make, in their original order.
#
# Examples from the app's tests
# follow_up_1("aaabccdddd", ["abcd", "aabccd", "abd", "aaaabcd"]) → ["abcd", "aabccd"]
# follow_up_1("", [""]) → [""]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + W), where n is the length of s and W is the total number of letters in
# all words | Space: O(m), where m is the length of the longest word (not counting the answer list; s
# adds at most 26 letters)
# Best answer: yes | Interview: strong
# It checks that the letters come in the same order, then that no letter is used more times than s
# has, and this works for all valid inputs.
# It is as fast as the best idea, because it reads s and each word only a small, fixed number of
# times.
# The names are clear, the helper function is small, and words that do not fit are skipped early. Two
# small fixes: the length check is not needed, since comparing the two lists already covers it, and a
# short note should say why total counts are safe here (s is sorted, so each letter sits in one
# group).

def follow_up_1(s, words):
    def get_order(s: str) -> list:
        order = []
        for ch in s:
            if not order or order[-1] != ch:
                order.append(ch)
        return order

    result = []
    text_count = Counter(s)
    text_order = get_order(s)
    for word in words:
        word_order = get_order(word)
        if len(word_order) != len(text_order) or word_order != text_order:
            continue
        word_count = Counter(word)
        for ch in word_order:
            if word_count[ch] > text_count[ch]:
                break
        else:
            result.append(word)
    return result


# FOLLOW-UP 2
#
# Can you do better than O(n) if the string is huge, using that it is sorted?
#
# Added by the app (not the interviewer's words)
# Same answer as the main problem, but the string is huge: use that it is sorted. For each distinct
# letter, binary search its first and last position instead of reading every letter.
#
# Examples from the app's tests
# follow_up_2("aaabccdddd") → [["a", 0, 2], ["d", 6, 9]]
# follow_up_2("") → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(k log n), where k is the number of different letters (at most 26 for a to z)
# | Space: O(1) extra, plus O(k) for the result list
# Best answer: yes | Interview: strong
# It works for all sorted strings, even an empty one, one letter, or all the same letter.
# It jumps from letter to letter with binary search (cutting the search range in half each step), so
# it is as fast as the best idea.
# The code is clean, with a well-named helper, a right time note, and safe edge cases. One small fix:
# "right - left + 1 > 2" would be easier to read if the count had its own name.

def follow_up_2(s):
    # time: O(distinct chars * log (n))
    n = len(s)
    left = 0
    result = []
    def find_last_index(left_index: int, ch: str) -> int:
        low, high = left_index - 1, n
        while low + 1 < high:
            mid = (low + high) // 2
            if s[mid] == ch:
                low = mid
            else:
                high = mid
        return low

    while left < n:
        right = find_last_index(left, s[left])
        if right - left + 1 > 2:
            result.append([s[left], left, right])
        left = right + 1
    return result
