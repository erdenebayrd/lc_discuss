# https://leetcode.com/discuss/post/1607525/

# PROBLEM
#
# You get two lists of words, first and second. Return every word w in second such that removing
# exactly one letter from w leaves an anagram of some word in first (same letters, any order). Keep
# the order of second.
# Example: first = ["ACT","SET","FOO"], second = ["TACK","TEST","BAR"] -> ["TACK","TEST"]. TACK minus
# K is TAC, an anagram of ACT. TEST minus T is TES, an anagram of SET.
#
# Added by the app (not the interviewer's words)
# - A word in second that appears twice is listed twice (assumed).
#
# Examples from the app's tests
# solve(["ACT", "SET", "FOO"], ["TACK", "TEST", "BAR"]) → ["TACK", "TEST"]
# solve(["A"], ["AA", "AB", "B"]) → ["AA", "AB"]
#
# CLAUDE'S MEASURE
# Correct: no | Time: O(T log L), where T is the count of all letters in both lists and L is the
# longest word length | Space: O(n + m + L), where n and m are the word counts of the two lists and L
# is the longest word length
# Best answer: yes | Interview: ok
# With first = [""] and second = ["A"], it gives [["A", ""]] and not ["A"]; an empty word in second
# makes it crash, and two different words can also get the same hash (a number that stands for a word)
# and give a wrong match.
# It is as fast as the best known way or faster, since each "remove one letter" check takes O(1) time;
# the sort adds only a small cost.
# The idea is smart and the names are mostly clear, but the hash class is a lot of code for this task,
# and it never checks that a hash match is a real match. The empty word code has bugs: len(text) == ""
# is never true, and one append adds a list, not a word.

class RollingHash:
    def __init__(self, base: int, mod: int, text: str) -> None: # O(len(text))
        self.n = len(text)
        self.base = base
        self.bases = [1] * self.n
        self.mod = mod
        self.hashes = [0] * self.n
        self.hashes[0] = ord(text[0])
        for i in range(1, self.n):
            self.bases[i] = (self.bases[i - 1] * self.base) % self.mod
            self.hashes[i] = (self.hashes[i - 1] * base + ord(text[i])) % self.mod

    def get_range_hash(self, left: int, right: int) -> int: # O(1)
        if left == 0:
            return self.hashes[right]
        length = right - left + 1
        return (self.hashes[right] - self.hashes[left - 1] * self.bases[length]) % self.mod

    def get_hash_after_removing_index(self, index: int) -> int:
        if index == 0:
            return self.get_range_hash(1, self.n - 1)
        if index == self.n - 1:
            return self.get_range_hash(0, self.n - 2)

        left_hash = self.get_range_hash(0, index - 1)
        right_hash = self.get_range_hash(index + 1, self.n - 1)
        right_length = self.n - index - 1
        return (left_hash * self.bases[right_length] + right_hash) % self.mod

def solve(first, second):
    base = 257
    mod = 1_000_000_007
    result = []
    if "" in first:
        for text in second:
            if len(text) == 1:
                result.append(text)

    seen = set()
    cleared = first[:]
    first = []
    for pattern in cleared:
        if len(pattern) == 0:
            continue
        first.append(pattern)

    for pattern in first:
        rl = RollingHash(base, mod, "".join(sorted(pattern)))
        hash_value = rl.get_range_hash(0, len(pattern) - 1)
        seen.add(hash_value)

    for text in second:
        if len(text) == 0:
            continue
        sorted_text = "".join(sorted(text))
        rl = RollingHash(base, mod, sorted_text)
        for i in range(len(text)):
            hash_value = rl.get_hash_after_removing_index(i)

            if hash_value in seen:
                result.append(text)
                break
    return result


# Follow-up 1: Return, for each word, which first-list word it matches.
# For each word w in second that works (remove one letter, get an anagram of a word in
# first), return [w, the word in first it matches]. If several first-list words match,
# give the one that comes first in first. Keep the order of second.
def follow_up_1(first, second):
    base = 257
    mod = 1_000_000_007
    result = []

    found = "" in first

    rank = {}
    for i in range(len(first)):
        pattern = first[i]
        if len(pattern) == 0:
            continue

        rl = RollingHash(base, mod, "".join(sorted(pattern)))
        hash_value = rl.get_range_hash(0, len(pattern) - 1)
        if hash_value in rank:
            continue
        rank[hash_value] = i

    inf = float('inf')
    for text in second:
        if len(text) == 0:
            continue
        if len(text) == 1:
            if found:
                result.append([text, ""])
            continue

        sorted_text = "".join(sorted(text))
        rl = RollingHash(base, mod, sorted_text)

        index = inf
        for i in range(len(text)):
            hash_value = rl.get_hash_after_removing_index(i)

            if hash_value in rank:
                index = min(index, rank[hash_value])
        if index != inf:
            pattern = first[index]
            result.append([text, pattern])

    return result


# Follow-up 2: Allow adding up to two letters.
# Now w works if removing one or two letters from it leaves an anagram of a word in first.
# Return those words, in the order of second.
def follow_up_2(first, second):
    patterns = defaultdict(list)
    for pattern in first:
        patterns[len(pattern)].append(Counter(pattern))

    def check(text_count, length):
        if length < 0:
            return False
        if length == 0:
            return 0 in patterns
        if length not in patterns:
            return False

        for pattern_count in patterns[length]:
            # compare -> pattern_count, text_count
            for ch in pattern_count:
                if ch not in text_count or pattern_count[ch] > text_count[ch]:
                    break
            else:
                return True
        return False

    result = []
    for text in second:
        count = Counter(text)
        if check(count, len(text) - 1) or check(count, len(text) - 2):
            result.append(text)
    return result


# Follow-up 3: The first list is fixed and second arrives as a stream.
# first is fixed. ops is a stream of words from second. Return, for each word, True if it
# works (the main rule) and False if not.
def follow_up_3(first, ops):
    base = 257
    mod = 1_000_000_007
    result = []

    found = "" in first

    seen = set()
    for i in range(len(first)):
        pattern = first[i]
        if len(pattern) == 0:
            continue

        rl = RollingHash(base, mod, "".join(sorted(pattern)))
        hash_value = rl.get_range_hash(0, len(pattern) - 1)
        seen.add(hash_value)

    for text in ops:
        if len(text) == 0:
            yield False
            continue
        if len(text) == 1:
            yield found
            continue

        sorted_text = "".join(sorted(text))
        rl = RollingHash(base, mod, sorted_text)

        res = False
        for i in range(len(text)):
            hash_value = rl.get_hash_after_removing_index(i)

            if hash_value in seen:
                res = True
                break

        yield res

    # return result
