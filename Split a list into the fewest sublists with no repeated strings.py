# https://leetcode.com/discuss/post/3098580/

# PROBLEM
#
# You get a list of strings that may repeat. Put every string into sublists so that no sublist holds
# the same string twice, using as few sublists as possible.
# Return the sublists, built this way so the answer is unique: go through the input in order, and put
# each string into sublist number t, where t counts how many times that string appeared before it.
# Example: ["a", "a", "b"] -> [["a", "b"], ["a"]].
# Example: ["a", "b", "c"] -> [["a", "b", "c"]].
#
# Added by the app (not the interviewer's words)
# - The empty list gives [].
# - Order inside a sublist follows the input order.
#
# Examples from the app's tests
# solve(["a", "a", "b"]) → [["a", "b"], ["a"]]
# solve(["a", "a"]) → [["a"], ["a"]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, and the empty list gives [], because list 0 is always made before
# list 1, and so on.
# It does a small, fixed amount of work for each string, and you must read each string at least once,
# so no way can be faster in big O.
# The code is short and easy to read, with mostly clear names, but "freq" is really the sublist
# number. The last loop could be one line, and you should show the imports for Counter and defaultdict
# and say why the sublists come out in the right order.

def solve(items):
    sublists = defaultdict(list)
    count = Counter()
    for item in items:
        sublists[count[item]].append(item)
        count[item] += 1

    result = []
    for freq in sublists:
        result.append(sublists[freq])
    return result
