# https://leetcode.com/discuss/post/5720580/

# PROBLEM
#
# A word's score is the sum of |w[i] - w[i+1]| over neighbouring letters (a = 1, ..., z = 26). For
# example "abd" scores 1 + 2 = 3.
# Given a dictionary and some query words, for each query return the dictionary word that is an
# anagram of it (same letters, same counts), is not the query itself, and has the highest score. Break
# ties by the smaller word alphabetically. Return "" if there is none.
# Example: dictionary = ["listen","silent","enlist","tinsel"], queries = ["listen"] -> ["tinsel"].
#
# Added by the app (not the interviewer's words)
# - The query word itself does not count, even if it is in the dictionary.
# - Ties go to the alphabetically smaller word.
# - Assumed: lowercase words only.
#
# Examples from the app's tests
# solve(["listen", "silent", "enlist", "tinsel"], ["listen"]) → ["tinsel"]
# solve(["abc"], ["abc", "xyz"]) → ["", ""]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O((N + Q) * L), where N = number of dictionary words, Q = number of queries, L
# = longest word length | Space: O(N * L)
# Best answer: yes | Interview: ok
# It works for all lowercase words, and it handles ties, repeat words, and a query that is its own
# best match.
# You must read each letter at least once, and this code does only a small, fixed amount of work per
# letter.
# The plan is good and fast, and the small helper functions are clear. But the part that keeps the top
# two words is long and hard to read, and the name "anagrams_sorted" is not quite true, as it holds
# only the top two.

def solve(dictionary, queries):
    def anagram_key(word: str) -> str: # O(len(word))
        result = []
        count = Counter(word)
        for i in range(26):
            ch = chr(ord('a') + i)
            if ch in count:
                result.append(ch + str(count[ch]))
        return "".join(result)

    def score(word: str) -> int: # O(len(word))
        total = 0
        for i in range(1, len(word)):
            total += abs(ord(word[i]) - ord(word[i - 1]))
        return total

    anagrams = defaultdict(list)
    for word in set(dictionary):
        word_key = anagram_key(word)
        word_score = score(word)
        anagrams[word_key].append((word_score, word))

    anagrams_sorted = defaultdict(list)
    for word_key in anagrams:
        max_scored_words = [(None, None), (None, None)] # first value is score, second is word
        for word_score, word in anagrams[word_key]:
            score1, word1 = max_scored_words[0]
            score2, word2 = max_scored_words[1]
            if score2 is None or score2 < word_score or (score2 == word_score and word2 > word):
                score2, word2 = word_score, word

            if score2 is not None and (score1 is None or score1 < score2 or (score1 == score2 and word1 > word2)):
                score1, word1, score2, word2 = score2, word2, score1, word1
            max_scored_words[0] = (score1, word1)
            max_scored_words[1] = (score2, word2)
        if score1 is not None:
            anagrams_sorted[word_key].append((score1, word1))
        if score2 is not None:
            anagrams_sorted[word_key].append((score2, word2))

    result = []
    for query_word in queries:
        key = anagram_key(query_word)
        if key not in anagrams_sorted:
            result.append("")
        else:
            _, word = anagrams_sorted[key][0] # highest scored word
            if word == query_word:
                if len(anagrams[key]) > 1:
                    _, word = anagrams_sorted[key][1]
                else:
                    word = ""
            result.append(word)
    return result


# FOLLOW-UP 1
#
# There are 10^5 questions. Answer each one in O(word length).
#
# Added by the app (not the interviewer's words)
# The input and the output are the same as in the main question.
#
# Examples from the app's tests
# follow_up_1(["listen", "silent", "enlist", "tinsel"], ["listen"]) → ["tinsel"]
# follow_up_1(["listen", "silent", "enlist", "tinsel"], ["tinsel", "inlets"]) → ["listen", "tinsel"]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(D + Q), where D is the count of all letters in the dictionary and Q is the
# count of all letters in the queries. One query takes O(word length). | Space: O(D + Q), to hold the
# dictionary words, their groups and the answers.
# Best answer: yes | Interview: ok
# It keeps the right best two words for each letter group, and it handles ties, repeat words and "no
# answer" well.
# It is as fast as the best idea: it counts letters with no sort, and each query looks at two words at
# most.
# The idea is strong and the small helpers are clear, but the "best two" part is long and hard to
# read, with many None checks. It also keeps full groups it does not need, and the name
# "anagrams_sorted" does not say that it holds only the top two.

def follow_up_1(dictionary, queries):
    return solve(dictionary, queries)
