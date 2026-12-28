# https://leetcode.com/discuss/post/8440699/

# PROBLEM
#
# Two strings are buddies if the distance between every pair of neighbouring letters is the same in
# both, counted around the alphabet (after z comes a). Examples: aaa and zzz are buddies; abc and xyz
# are buddies; aaa and zzy are not. Group all the buddy strings together.
#
# Added by the app (not the interviewer's words)
# - Strings only use small letters and are non-empty.
# - Buddies must have the same length.
# - Return the groups in any order.
# - A one-letter string has no neighbouring letters. Here it is a buddy only of the same letter: "a"
#   and "a" go together, "a" and "b" do not.
# - The strings inside a group can be in any order too.
#
# Examples from the app's tests
# solve(["abc", "def", "pat", "qbu"]) → [["abc", "def"], ["pat", "qbu"]]
# solve(["az", "zy", "cat", "bzs"]) → [["az", "zy"], ["cat", "bzs"]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n), where n is the count of all letters in all strings | Space: O(n), where n
# is the count of all letters in all strings
# Best answer: yes | Interview: strong
# It works for all valid inputs, also for one-letter words and for steps that go past z back to a.
# You must read each letter at least once, and this code reads each letter only a few times.
# The code is short and easy to read, and it handles one-letter words well. Small tips: name the map
# "groups", and show the import line for defaultdict (a map that makes an empty list for each new
# key).

def solve(strs):
    group = defaultdict(list)
    for word in strs:
        if len(word) == 1:
            group[word].append(word)
            continue

        key = []
        for i in range(1, len(word)):
            key.append((ord(word[i]) - ord(word[i - 1])) % 26)
        group[tuple(key)].append(word)
    return list(group.values())


# FOLLOW-UP 1
#
# One-letter strings such as a, b and c must go into different groups, but a, a and a stay in one
# group.
#
# Added by the app (not the interviewer's words)
# Return the groups. Each group keeps the order of the input, and the groups are in the order of their
# first strings.
#
# Examples from the app's tests
# follow_up_1(["a", "b", "a"]) → [["a", "a"], ["b"]]
# follow_up_1(["abc", "def", "pat", "qbu"]) → [["abc", "def"], ["pat", "qbu"]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n), where n is the count of all letters in all strings | Space: O(n), where n
# is the count of all letters in all strings
# Best answer: yes | Interview: strong
# It works for all valid inputs: one-letter strings group by their letter, and the order of the input
# is kept.
# It is as good as the best idea, as it looks at each letter only a small, fixed number of times.
# The code is short and clear, and it handles one-letter strings well. A small fix: use a name like
# "groups", not "group", and add a short note on why one-letter words are a special case.

def follow_up_1(strings):
    return solve(strings)


# FOLLOW-UP 2
#
# abc and yza must be in the same group, so the distance goes around: after z comes a.
#
# Added by the app (not the interviewer's words)
# Return the groups. All strings have at least 2 letters here. Each group keeps the order of the
# input, and the groups are in the order of their first strings.
#
# Examples from the app's tests
# follow_up_2(["abc", "yza"]) → [["abc", "yza"]]
# follow_up_2(["aaa", "zzz", "zzy"]) → [["aaa", "zzz"], ["zzy"]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n * k), where n is the number of strings and k is the length of the longest
# one | Space: O(n * k)
# Best answer: yes | Interview: strong
# It goes around from z to a the right way, and it keeps the input order in and between groups.
# It reads each letter only a few times, and any answer must read all the letters at least once.
# The code is short and clear, it handles one-letter strings, and it uses the main answer again with
# no copied code. A small fix: call it "groups", not "group", and add a short note on why % 26 is
# there.

def follow_up_2(strings):
    return solve(strings)
