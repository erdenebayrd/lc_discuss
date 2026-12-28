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
# Correct: no | Time: O(n + A), where n is the number of words and A is the total number of attributes
# | Space: O(n + A)
# Best answer: yes | Interview: ok
# It breaks when a word lists the same attribute twice: for [['a', ['x', 'x']], ['b', ['x', 'x']],
# ['c', ['x']]] all words tie, so the answer is 'a', but the code returns 'c'.
# It reads each word and each attribute only a few times, and any answer must read them all at least
# once.
# The main idea is smart and fast, and ties are handled well. But the step that adds "_0", "_1" to
# names is not needed and causes the bug, and names like "res", "length" and "total" do not say what
# they hold.

def solve(items):
    if not items:
        return ""
    freq = defaultdict(int)
    n = len(items)
    updated = []
    for _, attributes in items:
        count = Counter(attributes)
        updated_attributes = []
        for attribute in count:
            for i in range(count[attribute]):
                updated_attributes.append(attribute + "_" + str(i))
        for attribute in updated_attributes:
            freq[attribute] += 1
        updated.append(updated_attributes)

    total = 0
    for attribute in freq:
        total += int(freq[attribute] >= n - 1)

    res = -1
    length = -1
    for i in range(len(items)):
        attributes = updated[i]
        count = 0
        for attribute in attributes:
            if freq[attribute] == n - 1:
                count += 1
        if length < total - count:
            length = total - count
            res = i
    return items[res][0]
