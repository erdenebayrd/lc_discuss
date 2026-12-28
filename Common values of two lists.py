# https://www.geeksforgeeks.org/interview-experiences/google-interview-experience-for-swe/

# PROBLEM
#
# Return the values that appear in both a and b. A value that appears x times in a and y times in b
# appears min(x, y) times in the answer. Return the answer sorted.
# Example: a = [1, 2, 2, 3], b = [2, 2, 2, 4] -> [2, 2].
#
# Added by the app (not the interviewer's words)
# - Are the lists sorted? Not always.
# - Size? Up to 10^5 each.
#
# Examples from the app's tests
# solve([1, 2, 2, 3], [2, 2, 2, 4]) → [2, 2]
# solve([1], [2]) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + m + k log k), where n and m are the list sizes and k is the size of the
# answer. Worst case: O(n log n) when both lists have size n. | Space: O(n + m)
# Best answer: yes | Interview: strong
# It takes each shared value the right number of times, and it also works for empty lists and lists
# that are not sorted.
# The answer must be sorted, and you sort only the answer, not both full lists.
# The names are clear and the steps are easy to follow. One small point: the sets are extra work, as
# the counts already tell you which values are in both lists.

def solve(a, b):
    intersects = set(a) & set(b)
    count_a = Counter(a)
    count_b = Counter(b)
    result = []
    for value in intersects:
        result.extend([value] * min(count_a[value], count_b[value]))
    return sorted(result)


# FOLLOW-UP 1
#
# Both lists are sorted, and one is much longer than the other.
#
# Added by the app (not the interviewer's words)
# The input and the answer are as in the main question, only sorted from small to large.
#
# Examples from the app's tests
# follow_up_1([1, 2, 2, 3], [2, 2, 2, 4]) → [2, 2]
# follow_up_1([5], [1, 2, 3, 4, 5, 6, 7, 8, 9]) → [5]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(m log n), where m is the size of the short list and n is the size of the long
# list | Space: O(m) for the answer
# Best answer: yes | Interview: strong
# It works for all sorted lists, also with empty lists, repeated values, and either list being the
# long one.
# It jumps over big parts of the long list and does not read it all, so it is as good as the best idea
# in big O; a small hint: each search looks at the whole list again, even the part you have already
# passed.
# The three cases are clear, and equal values are taken in one step. To make it cleaner, drop the
# extra name "index" and split the long "length" line into two counts.

def follow_up_1(a, b):

    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            index = bisect.bisect_left(a, b[j])
            i = index
        elif a[i] > b[j]:
            index = bisect.bisect_left(b, a[i])
            j = index
        else:
            length = min(bisect.bisect_right(a, a[i]) - i, bisect.bisect_right(b, b[j]) - j)
            value = a[i]
            result.extend([value] * length)
            i += length
            j += length
    return result


# FOLLOW-UP 2
#
# b is on a disk and too big for the memory.
#
# Added by the app (not the interviewer's words)
# b comes as a stream and must be read only once and not saved. Return the common values sorted.
#
# Examples from the app's tests
# follow_up_2([1, 2, 2, 3], [2, 2, 2, 4]) → [2, 2]
# follow_up_2([3, 1], [9, 1, 8, 3, 7, 1]) → [1, 3]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n + m + k log k), where n = size of a, m = size of b, k = size of the answer
# | Space: O(n), where n = size of a
# Best answer: yes | Interview: strong
# It takes each value the right number of times, reads b only once, and does not save b.
# It is the same main idea with the same big O, but one small thing is slow: it keeps reading b even
# when nothing in a is left to match.
# The code is short, the names are clear, and empty lists work with no extra code. To do even better,
# think about when you can stop reading b, and say what you would do if a is also too big for the
# memory.

def follow_up_2(a, b):
    result = []
    count = Counter(a)
    for value in b:
        if value in count:
            result.append(value)
            count[value] -= 1
            if count[value] == 0:
                del count[value]
    return sorted(result)
