# https://leetcode.com/discuss/post/6115417/

# PROBLEM
#
# Player 1 has a die with faces a (any integers, any number of faces) and player 2 has a die with
# faces b. Both roll once; every face is equally likely. Player 1 wins if their number is strictly
# bigger.
# Return the number of face pairs (i, j) where a[i] > b[j].
# Example: a = [2, 2, 4, 4, 9, 9], b = [3, 3, 3, 3, 3, 3] -> 24.
#
# Added by the app (not the interviewer's words)
# - Equal numbers are not a win for either player.
#
# Examples from the app's tests
# solve([2, 2, 4, 4, 9, 9], [3, 3, 3, 3, 3, 3]) → 24
# solve([1], [1]) → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n + m log m) | Space: O(n + m)
# Best answer: yes | Interview: strong
# It works for all inputs, with repeat faces, equal numbers, negative numbers and empty lists.
# It matches the best known answer: the sorts take most of the time, and the walk after them goes
# through each list only once.
# The code is short, clear and easy to follow, with good names like sorted_a and count. Remove the
# leftover notes at the end, and loop over the values of sorted_a directly, since i is only used to
# read them.

def solve(a, b):
    sorted_a = sorted(a)
    sorted_b = sorted(b)

    n = len(a)
    m = len(b)
    count = j = 0
    for i in range(n):
        while j < m and sorted_b[j] < sorted_a[i]:
            j += 1
        count += j
    return count
    #      V
    #[-5, -1]
    #[-3]
    #     ^
