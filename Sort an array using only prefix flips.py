# Created by Claude

# PROBLEM
#
# arr is a permutation of 1..n. A flip with value k reverses arr[0..k-1]. Return a list of k values
# that sorts arr, using at most 10 * n flips.
# Test checks: applying your flips sorts arr, there are at most 10n of them, and each k is between 1
# and n.
# Example: arr = [3,2,4,1] -> one answer is [4,2,4,3].
# Example: arr = [1,2,3] -> [] works.
#
# Notes
# - Any valid list is accepted.
#
# Examples
# solve([3, 2, 4, 1]) → [4, 2, 4, 3]
# solve([1, 2, 3]) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n^2) | Space: O(n)
# Best answer: yes | Interview: strong
# It puts the biggest number left in its place each round, and it uses only 2n flips, well under the
# 10n limit.
# It has the same speed as the best known answer: n rounds, and each round looks at up to n numbers.
# The names are clear, the code is short, and the small flip helper makes it easy to read. Two small
# things to fix: it still flips when a number is already in place, and it copies the same part of the
# list more than once per round.

def solve(arr):
    n = len(arr)

    def flip(k):
        return arr[:k][::-1] + arr[k:]

    result = []
    for right in range(n - 1, -1, -1):
        value = max(arr[:right + 1])
        index = arr[:right + 1].index(value)
        result.append(index + 1)
        result.append(right + 1)
        arr = flip(index + 1)
        arr = flip(right + 1)

    return result
