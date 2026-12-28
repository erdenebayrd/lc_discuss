# https://leetcode.com/discuss/post/1203274/

# PROBLEM
#
# You get a sentence (words separated by single spaces) and a target word. Can you spell target by
# picking its letters in order, each letter from a different word, and the words used must go from
# left to right (later letters come from later words)? You may skip words. Return true or false.
# Example: sentence = "abc prq def at pqr the hello", target = "breath" -> true
# b from "abc", r from "prq", e from "def", a from "at", t from "the", h from "hello".
#
# Added by the app (not the interviewer's words)
# - An empty target is always possible.
#
# Examples from the app's tests
# solve("abc prq def at pqr the hello", "breath") → true
# solve("abc", "ab") → false
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + m), where n is the length of the sentence and m is the length of the
# target | Space: O(n), because split makes a list of all the words
# Best answer: yes | Interview: strong
# It takes the first word that has each letter, then moves on, and this also works for an empty target
# or an empty sentence.
# It looks at each word at most once, and in the worst case you must read the whole sentence anyway.
# The code is short, clear, and stops early when a letter cannot be found. Small fixes: "words" is a
# better name than "text", "i" is better than "left", and the empty target check at the top is not
# needed.

def solve(sentence, target):
    if not target:
        return True
    text = sentence.split(" ")
    n = len(text)
    left = 0
    for ch in target:
        while left < n and ch not in text[left]:
            left += 1
        if left == n:
            return False
        left += 1
    return True


# FOLLOW-UP 1
#
# The next letter must come from a word at most k words after the previous one.
#
# Added by the app (not the interviewer's words)
# Same as the main problem, but each next letter must come from a word that is at most k words after
# the word of the previous letter (and still later than it). The first letter may come from any word.
#
# Examples from the app's tests
# follow_up_1("abc prq def at pqr the hello", "breath", 1) → false
# follow_up_1("abc prq def at pqr the hello", "breath", 2) → true
#
# CLAUDE'S MEASURE
# Correct: no | Time: O(L + n * m * log n), where L = all letters in the sentence, n = number of
# words, m = target length | Space: O(L), for the saved list of word spots for each letter (at most 26
# * n spots)
# Best answer: no | Interview: weak
# It breaks on sentence "a b b x c", target "abc", k = 2: the answer should be true, but the code
# picks the first "b", finds "c" too far away, and returns false.
# It is wrong on some inputs, and it is also slow because it walks through the target again from each
# start word; hint: is the first word that fits always the best pick for the middle letters?
# The code is easy to read, the empty target is handled, and trying each start word is a good step.
# But the main idea is wrong for the middle letters, and the tests did not catch it, so the candidate
# should try small tricky cases by hand.

def follow_up_1(sentence, target, k):
    if not target:
        return True

    text = sentence.split(" ")
    n = len(text)

    pos = defaultdict(list)
    for i in range(n):
        word = text[i]
        for ch in set(word):
            pos[ch].append(i)

    if target[0] not in pos:
        return False

    def find(start_index, ch: str) -> int:
        if start_index >= n or ch not in pos:
            return -1

        index = bisect.bisect_left(pos[ch], start_index)
        if index == len(pos[ch]):
            return -1
        return pos[ch][index]

    for index in pos[target[0]]: # different starting indices
        j = index
        prev = index
        for i in range(1, len(target)):
            j = find(j + 1, target[i])
            if j == -1 or j - prev > k:
                break
            prev = j
        else:
            return True
    return False
