# https://leetcode.com/discuss/post/2626025/

# PROBLEM
#
# A cyclist's Eddington number is the largest whole number E such that they have ridden at least E
# miles on at least E different days. Given a list of daily ride distances (whole miles), return the
# Eddington number.
# Example: [6, 3, 0, 1, 5] -> 3. Three rides are at least 3 miles (6, 3, 5), but only two rides are at
# least 4 miles.
#
# Added by the app (not the interviewer's words)
# - An empty list gives 0.
# - Assumed: the list is not sorted.
#
# Examples from the app's tests
# solve([6, 3, 0, 1, 5]) → 3
# solve([]) → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(n)
# Best answer: no | Interview: ok
# It goes from the longest ride to the shortest and counts up the right way, and an empty list gives
# 0.
# The sort is the slow part; ask yourself if you really need the rides in full order.
# The code is short, clear and handles an empty list, but it is not the fastest way. It could stop at
# the first ride that is too short, and the leftover "Write your code here" note should go.

def solve(rides):
    # Write your code here
    sorted_rides = sorted(rides)
    E = 0
    n = len(rides)
    for i in range(n - 1, -1, -1):
        if sorted_rides[i] >= E + 1:
            E += 1
    return E


# Follow-up 1: Rides arrive one at a time. Report the Eddington number after every ride.
# Return a list: the Eddington number after each ride, in order.
def follow_up_1(rides):
    import heapq
    min_heap = []
    E = 0
    result = []
    for ride in rides:
        heapq.heappush(min_heap, ride)
        while min_heap and min_heap[0] <= E:
            heapq.heappop(min_heap)
        E = max(E, min(E + 1, len(min_heap)))
        result.append(E)
    return result


# Follow-up 2: The list is already sorted from longest to shortest. Can you beat O(n)?
# The rides are sorted from longest to shortest. Aim for O(log n). Return the Eddington
# number.
def follow_up_2(rides):
    n = len(rides)
    def check(E: int) -> bool:
        return rides[E - 1] >= E

    low, high = 0, n + 1
    while low + 1 < high:
        mid = (low + high) // 2
        if check(mid):
            low = mid
        else:
            high = mid
    return low


# Follow-up 3: How would you answer 'how many more rides of at least E+1 miles do I need to reach E+1'?
# Return how many more rides of at least E+1 miles are needed to reach E+1, where E is the
# Eddington number now.
def follow_up_3(rides):
    pass
