# https://leetcode.com/discuss/post/2633084/

# PROBLEM
#
# You get rows, each a list of words, and a list of queries, each a list of filter words. For a query,
# take every row that contains all of its filter words, and collect the words in those rows that are
# not filter words.
# Return, for each query, the collected words sorted, with no repeats.
# Example: rows =
# [["apple","facebook","google"],["banana","facebook"],["facebook","google","tesla"],["intuit","google","facebook"]],
# queries = [["apple"],["facebook","google"]] -> [["facebook","google"],["apple","intuit","tesla"]].
#
# Added by the app (not the interviewer's words)
# - Order of words inside a row or a query does not matter.
# - A query that matches no row returns [].
#
# Examples from the app's tests
# solve([["apple", "facebook", "google"], ["banana", "facebook"], ["facebook", "google", "tesla"], ["intuit", "google", "facebook"]], [["apple"], ["facebook", "google"]]) → [["facebook", "google"], ["apple", "intuit", "tesla"]]
# solve([["a", "b"]], [["c"]]) → [[]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(N + U log U + sum over queries of (k log k + k*s + M + R log R)), where N =
# all words in all rows, U = different words, k = words in the query, s = rows that hold the rarest
# query word, M = words in the matching rows, R = words in the answer | Space: O(N + Q + A), where N =
# all words in all rows, Q = all words in all queries, A = all words in the answers
# Best answer: yes | Interview: ok
# It works for all valid inputs, even an empty query, a word in no row, or the same word twice.
# It starts with the rarest word and reads only the rows that match; the one small waste is that it
# sorts all words at the start, even if no query is empty.
# The idea is strong, the names are clear, and edge cases are handled, but it took 13 submits. Loop
# over the items, not over index numbers, show the defaultdict import, and note that repeat queries
# share the same list, so a change to one answer changes the other.

def solve(rows, queries):
    uniq_rows = [frozenset(row) for row in rows]

    all_uniq_words = set()
    inverted_indices = defaultdict(set)
    for i in range(len(uniq_rows)):
        for word in uniq_rows[i]:
            inverted_indices[word].add(i)
            all_uniq_words.add(word)

    sorted_all_uniq_words = sorted(all_uniq_words)

    result = []
    cache = {}

    for query in queries:
        qset = frozenset(query)
        if qset in cache:
            result.append(cache[qset])
            continue

        if not query:
            cache[qset] = sorted_all_uniq_words
            result.append(cache[qset])
            continue

        ordered = []
        for i in range(len(query)):
            ordered.append(inverted_indices[query[i]])
        ordered.sort(key=lambda x: len(x))

        intersected_indices = set(ordered[0])
        for indices in ordered[1:]:
            intersected_indices &= indices

        current = set()
        for index in intersected_indices:
            others = uniq_rows[index] - qset
            current |= others

        cache[qset] = sorted(current)
        result.append(cache[qset])
    return result
