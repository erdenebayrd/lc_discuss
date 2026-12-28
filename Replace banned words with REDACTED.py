# https://leetcode.com/discuss/post/6372760/

# PROBLEM
#
# Given a text and a list of banned words, replace every banned word in the text with "REDACTED". Only
# whole words count: a word is a run of letters and digits, and everything else (spaces, punctuation)
# stays as it is.
# Example: text = "The cat, the CAT and catalog.", banned = ["cat"] -> "The REDACTED, the REDACTED and
# catalog.".
#
# Added by the app (not the interviewer's words)
# - Assumed: matching ignores upper/lower case.
# - 'catalog' is a different word and stays.
#
# Examples from the app's tests
# solve("The cat, the CAT and catalog.", ["cat"]) → "The REDACTED, the REDACTED and catalog."
# solve("", ["x"]) → ""
#
# CLAUDE'S MEASURE
# Correct: not sure | Time: O(n + m), where n is the text length and m is the total length of the
# banned words | Space: O(n + m)
# Best answer: yes | Interview: strong
# It is right for plain English text, but if letters like "é" are allowed it breaks: with "caf"
# banned, "café" turns into "REDACTEDé".
# It reads the text once and looks up each word in a set (a fast lookup list), and you can't do better
# than reading all the input once.
# The code is clean and simple, and it handles a word at the very end of the text. Small fixes: give
# "helper" a clearer name, skip the lookup when the word is empty (a "" in the banned list would add
# extra REDACTED), and ask which letters count.

def solve(text, banned):
    def is_char(ch: str) -> bool:
        return 'a' <= ch <= 'z' or '0' <= ch <= '9' or 'A' <= ch <= 'Z'

    banned_words = set([word.lower() for word in banned])
    result = []
    word = []
    redacted = "REDACTED"
    def helper(word) -> str:
        _word = "".join(word)
        if _word.lower() in banned_words:
            return redacted
        return _word

    for ch in text:
        if is_char(ch):
            word.append(ch)
        else:
            result.append(helper(word))
            result.append(ch)
            word = []


    result.append(helper(word))

    return "".join(result)


# FOLLOW-UP 1
#
# The text is a huge file that does not fit in memory.
#
# Added by the app (not the interviewer's words)
# The text is a huge file read in pieces: chunks is the list of pieces in order. Handle one piece at a
# time (a word can be cut between two pieces) and return the full output text.
#
# Examples from the app's tests
# follow_up_1(["The cat, the C", "AT and catalog."], ["cat"]) → "The REDACTED, the REDACTED and catalog."
# follow_up_1([], ["x"]) → ""
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + b), where n is the number of letters and signs in all pieces, and b is
# the total size of the banned words | Space: O(n + b), because the full output is kept and returned,
# as the task asks; apart from the output, it needs only one piece, one word and the banned words
# Best answer: yes | Interview: strong
# It keeps the open word from one piece to the next, so cut words, empty pieces and a word at the very
# end all work.
# It reads each character once and holds only the word that is not finished yet, so no faster way is
# needed.
# The code is clear, and the small helper avoids writing the same check twice. Small fixes: "helper"
# and "_word" are weak names, "is_char" is copied from solve, and the last "word = []" does nothing.

def follow_up_1(chunks, banned):
    def is_char(ch: str) -> bool:
        return 'a' <= ch <= 'z' or '0' <= ch <= '9' or 'A' <= ch <= 'Z'

    banned_words = set([word.lower() for word in banned])
    result = []
    word = []
    redacted = "REDACTED"

    def helper(word: list) -> str:
        _word = "".join(word)
        if _word.lower() in banned_words:
            return redacted
        else:
            return _word

    for chunk in chunks:
        for ch in chunk:
            if is_char(ch):
                word.append(ch)
            else:
                if word:
                    result.append(helper(word))
                    word = []
                result.append(ch)
    if word:
        result.append(helper(word))
        word = []
    return "".join(result)
