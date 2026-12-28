# https://leetcode.com/discuss/post/4834179/

# PROBLEM
#
# A bit array of length n is hidden from you. You may only call query(L, R), which returns True if
# there is at least one 1 at positions L..R (both included). The array is sparse: it has only k ones
# and k is much smaller than n. Return the positions of all the 1s in increasing order, using far
# fewer than n queries.
# In this version solve(bits) gets the array only so it can build query for you; your code must look
# at it only through query.
# Example: bits = [0,0,1,0,0,0,1,0] -> [2, 6].
# Example: bits = [0,0,0,0] -> [].
#
# Examples from the app's tests
# solve([0, 0, 1, 0, 0, 0, 1, 0]) → [2, 6]
# solve([0, 0, 0, 0]) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(k log n) queries, where k is the number of ones (plus O(n) one time to build
# query) | Space: O(log n) for the call stack (the memory used by nested calls), not counting the O(n)
# list for query and the output
# Best answer: yes | Interview: strong
# It works for all valid inputs, even an empty array, all zeros, or all ones.
# It skips each part with no ones, so the number of queries is as low as it can be in big O.
# The code is short and clean, handles edge cases, and finds the ones in the right order with no sort.
# The name "dc" is not clear, and you could save some queries by thinking about what a "no" on the
# left half tells you.

def solve(bits):
    n = len(bits)
    prefix = bits[:] # just for query func
    for i in range(1, n):
        prefix[i] += prefix[i - 1]

    def query(left: int, right: int) -> bool:
        if left == 0:
            return prefix[right] > 0
        return (prefix[right] - prefix[left - 1]) > 0

    result = []
    def dc(left: int, right: int) -> None:
        if left > right or not query(left, right):
            return

        if left == right:
            result.append(right)
            return

        mid = (left + right) // 2
        dc(left, mid)
        dc(mid + 1, right)


    dc(0, n - 1)
    return result


# Follow-up 1: Do it without recursion and with O(1) extra space.
# Same as the main problem (only use query(L, R), built for you from bits), but use no
# recursion and only O(1) extra space besides the answer.
def follow_up_1(bits):
    n = len(bits)
    prefix = bits[:] # just for query func
    for i in range(1, n):
        prefix[i] += prefix[i - 1]

    def query(left: int, right: int) -> bool:
        if left == 0:
            return prefix[right] > 0
        return (prefix[right] - prefix[left - 1]) > 0

    def find(left: int, right: int) -> int:
        if left > right:
            return -1
        low, high = left - 1, right + 1
        while low + 1 < high:
            mid = (low + high) // 2
            if query(left, mid):
                high = mid
            else:
                low = mid
        if high == right + 1:
            return -1
        return high

    index = left = 0
    result = []
    while (index:=find(left, n - 1)) != -1:
        result.append(index)
        left = index + 1
    return result


# Follow-up 2: Each query now costs time proportional to R - L + 1. Does your plan change?
# Each call of query(L, R) now costs R - L + 1. Use only query (built for you inside
# solve). Return [positions of the 1s, your total cost]. To pass, the positions must be
# right and the total cost must be no higher than the growing-steps plan.
def follow_up_2(bits):
    pass
