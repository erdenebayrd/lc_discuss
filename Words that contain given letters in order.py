# https://leetcode.com/discuss/post/5894935/

# PROBLEM
#
# Given a list of words and a list of characters, return the words that contain all the characters in
# the same order (not necessarily next to each other).
# Example: words = ["names","animosity","graph"], chars = ["n","m","s"] -> ["names","animosity"].
#
# Added by the app (not the interviewer's words)
# - Keep the words in their original order.
# - An empty character list matches every word.
#
# Examples from the app's tests
# solve(["names", "animosity", "graph"], ["n", "m", "s"]) → ["names", "animosity"]
# solve(["a"], []) → ["a"]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n), where n is the total number of letters in all words | Space: O(1) extra
# space, not counting the result list
# Best answer: yes | Interview: strong
# It works for all valid inputs, even an empty list of characters, empty words, and repeated letters.
# It looks at each letter at most once, and in the worst case you must read all the letters.
# The code is short, the names are clear, and it stops early once all characters are found. One small
# tip: say that O(1) space does not count the result list.

def solve(words, chars):
    # time: O(total number of chars of words)
    # space: O(1)
    result = []
    for word in words:
        index = 0
        for ch in word:
            if index >= len(chars):
                break
            if ch == chars[index]:
                index += 1
        if index >= len(chars):
            result.append(word)
    return result


# FOLLOW-UP 1
#
# Many words and one long character list: how many words match, fast?
#
# Added by the app (not the interviewer's words)
# Return only how many words contain all the characters in the same order.
#
# Examples from the app's tests
# follow_up_1(["names", "animosity", "graph"], ["n", "m", "s"]) → 2
# follow_up_1([], ["a"]) → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(total letters in all words) | Space: O(1)
# Best answer: yes | Interview: strong
# It works for all valid inputs, even an empty letter list, an empty word, or no words.
# It reads each word at most once, so its big O is the best you can get. Small hint: can some words be
# ruled out before you read any letters?
# The code is short and clear, stops early, and only counts, so it builds no extra list. The loop is
# copied from the main answer, so a small shared helper (a function both can call) would be cleaner.

def follow_up_1(words, chars):
    count = 0
    n = len(chars)
    for word in words:
        index = 0
        for ch in word:
            if index >= n:
                break
            if ch == chars[index]:
                index += 1
        if index == n:
            count += 1
    return count
