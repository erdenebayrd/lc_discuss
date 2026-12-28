# https://leetcode.com/discuss/post/1892555/

# PROBLEM
#
# You get the number of likes on each of a creator's posts. Their score is the largest h such that at
# least h posts have h or more likes each.
# Return the score.
# Example: likes = [3, 0, 6, 1, 5] -> 3 (three posts have at least 3 likes).
#
# Added by the app (not the interviewer's words)
# - h can be 0.
# - Likes are non-negative integers.
# - The list can be empty, then the score is 0.
#
# Examples from the app's tests
# solve([3, 0, 6, 1, 5]) → 3
# solve([1, 3, 1]) → 1
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(1)
# Best answer: no | Interview: strong
# It gives the right score for all valid lists, even an empty list, all zeros, or very big numbers.
# It is close, but it reads the whole list again for each guess of h; try to learn enough from the
# list in one read.
# The code is clean, the names are clear, and the empty list is handled. The name "check" could say
# more, and a short note on why the search works would help.

def solve(likes):
    if not likes:
        return 0

    n = len(likes)
    def check(h: int) -> bool:
        count = 0
        for like in likes:
            count += int(h <= like)
        return count >= h

    low, high = 0, n + 1
    while low + 1 < high:
        mid = (low + high) // 2
        if check(mid):
            low = mid
        else:
            high = mid
    return low


# FOLLOW-UP 1
#
# Do it in O(n) time.
#
# Added by the app (not the interviewer's words)
# Do it in O(n) time with counting (no sorting).
#
# Examples from the app's tests
# follow_up_1([3, 0, 6, 1, 5]) → 3
# follow_up_1([1, 3, 1]) → 1
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It gives the right score for all valid lists, even an empty list, all zeros, or very big like
# counts.
# It counts the likes and does not sort, so it is as fast as the best known way.
# The code is short and clear, and it handles the empty list and big numbers well. Two small points:
# the name "current" could say what it counts, and the last loop keeps going after the answer is
# known.

def follow_up_1(likes):
    if not likes:
        return 0

    n = len(likes)
    count = [0] * (n + 1)
    for like in likes:
        if like >= n:
            count[n] += 1
        else:
            count[like] += 1

    h = current = 0
    for value in range(n, 0, -1):
        current += count[value]
        h = max(h, min(value, current))
    return h
