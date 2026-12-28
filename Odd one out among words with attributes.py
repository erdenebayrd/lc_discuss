# https://www.geeksforgeeks.org/interview-experiences/google-interview-experience-swe-fte-on-campus-2024/

# PROBLEM
#
# items is a list of [word, attributes]. Return the word whose removal leaves the other words sharing
# the most attributes (the size of the set of attributes that every remaining word has). If several
# words tie, return the first one in the list.
# Example: [['red', ['colour', 'warm']], ['blue', ['colour', 'cool']], ['green', ['colour', 'cool']],
# ['cow', ['animal', 'farm']], ['yellow', ['colour', 'warm']]] -> 'cow' (the rest all share 'colour').
#
# Added by the app (not the interviewer's words)
# - At least two items? Yes.
# - Size? Up to 10^4 words, total attributes up to 10^5.
#
# Examples from the app's tests
# solve([["red", ["colour", "warm"]], ["blue", ["colour", "cool"]], ["green", ["colour", "cool"]], ["cow", ["animal", "farm"]], ["yellow", ["colour", "warm"]]]) → "cow"
# solve([["a", ["x"]], ["b", ["y"]]]) → "a"
#
# CLAUDE'S MEASURE
# Correct: not sure | Time: O(n + A), where n is the number of words and A is the count of all
# attributes in all lists | Space: O(U), where U is the number of different attributes
# Best answer: yes | Interview: ok
# It is right if no word lists the same attribute twice, but the task does not rule that out, and
# [['a', ['x', 'x']], ['b', ['y']], ['c', ['y']]] gives 'b' when it should give 'a'.
# It reads each attribute only a fixed number of times, and any answer must read all the input at
# least once.
# The idea is smart, the steps are easy to follow, and ties are handled well. But names like "total"
# and "count" are vague, repeats in a list are not handled, the import for defaultdict is not shown,
# and it took 6 submits.

def solve(items):
    if not items:
        return ""
    freq = defaultdict(int)
    n = len(items)
    for _, attributes in items:
        for attribute in attributes:
            freq[attribute] += 1

    total = 0
    for attribute in freq:
        total += int(freq[attribute] >= n - 1)

    res = ""
    length = -1
    for word, attributes in items:
        count = 0
        for attribute in attributes:
            if freq[attribute] == n - 1:
                count += 1
        if length < total - count:
            length = total - count
            res = word
    return res
