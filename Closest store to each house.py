# https://leetcode.com/discuss/post/350248/

# PROBLEM
#
# Houses and stores sit on a number line. For each house, return the location of the closest store. If
# two stores are equally close, pick the one with the smaller location.
# Examples:
# houses = [5,10,17], stores = [1,5,20,11,16] -> [5,11,16]
# houses = [2,4,2], stores = [5,1,2,3] -> [2,3,2]
# houses = [4,8,1,1], stores = [5,3,1,2,6] -> [3,6,1,1]
#
# Added by the app (not the interviewer's words)
# - The output keeps the order of the houses.
#
# Examples from the app's tests
# solve([5, 10, 17], [1, 5, 20, 11, 16]) → [5, 11, 16]
# solve([2, 4, 2], [5, 1, 2, 3]) → [2, 3, 2]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O((n + m) log m), where n = number of houses, m = number of stores | Space:
# O(m) for the sorted stores, plus O(n) for the answer list
# Best answer: yes | Interview: ok
# It works for all valid inputs, even with ties, repeats, and houses to the left or right of all
# stores.
# It matches the best known big O: sort the stores once, then do quick searches for each house.
# The names are mostly clear and the edge cases are handled well. But the same search is written twice
# for each house, so think about what the first search already tells you when it ends.

def solve(houses, stores):
    if not stores:
        return []

    sorted_stores = sorted(stores)
    n = len(sorted_stores)
    inf = float('inf')
    result = []
    for house in houses:
        # lower or equal closest
        low, high = -1, n
        while low + 1 < high:
            mid = (low + high) // 2
            if sorted_stores[mid] <= house:
                low = mid
            else:
                high = mid

        left = inf
        if low != -1:
            left = sorted_stores[low]

        # higher closest
        low, high = -1, n
        while low + 1 < high:
            mid = (low + high) // 2
            if house < sorted_stores[mid]:
                high = mid
            else:
                low = mid

        right = inf
        if high != n:
            right = sorted_stores[high]

        if abs(house - left) <= abs(house - right):
            result.append(left)
        else:
            result.append(right)
    return result


# FOLLOW-UP 1
#
# Return the k closest stores for each house.
#
# Added by the app (not the interviewer's words)
# For each house return its k closest stores, closest first (on a tie, the smaller location first). If
# there are fewer than k stores, return them all.
#
# Examples from the app's tests
# follow_up_1([5, 10, 17], [1, 5, 20, 11, 16], 2) → [[5, 1], [11, 5], [16, 20]]
# follow_up_1([2, 4, 2], [5, 1, 2, 3], 3) → [[2, 1, 3], [3, 5, 2], [2, 1, 3]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(m log m + n * (log m + k log k)), where n = houses, m = stores, and k is at
# most m | Space: O(m + k) extra, plus O(n * k) for the answer
# Best answer: no | Interview: ok
# It works for all valid inputs, with ties, repeats, and k bigger than the number of stores.
# It is close, but the heap (a tool that keeps items in rank order) adds slow work for each house;
# hint: the stores are already sorted, so do you need to rank them again?
# The names are clear, and the idea to look only near the house is good. But the heap and the minus
# signs make it harder to read, and with no stores it gives one empty list, not one for each house.

def follow_up_1(houses, stores, k):
    if not stores:
        return [[]]
    n = len(stores)
    sorted_stores = sorted(stores)
    result = []
    for house in houses:
        index = bisect.bisect_left(sorted_stores, house)
        left = max(0, index - k - 1)
        right = min(index + k + 1, n - 1)
        max_heap = []
        for i in range(left, right + 1):
            store = sorted_stores[i]
            dist = abs(house - store)
            heapq.heappush(max_heap, (-dist, -store))

        while len(max_heap) > k:
            heapq.heappop(max_heap)

        closest = []
        while max_heap:
            _, store = heapq.heappop(max_heap)
            closest.append(-store)
        result.append(closest[::-1])
    return result


# FOLLOW-UP 2
#
# Stores open and close over time between queries.
#
# Added by the app (not the interviewer's words)
# Stores open and close. ops is a list of ["open", x], ["close", x] and ["ask", h]. For each ask
# return the closest open store to house h (smaller location on a tie), or -1 if none is open.
#
# Examples from the app's tests
# follow_up_2([1, 5, 20], [["ask", 10], ["open", 11], ["ask", 10], ["close", 5], ["ask", 4]]) → [5, 11, 1]
# follow_up_2([], [["ask", 3]]) → [-1]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O((m + q) log m), where m is the most stores held at once and q is the number
# of ops (add and remove are close to log m in practice) | Space: O(m + q), for the stores and the
# answers
# Best answer: yes | Interview: strong
# It gives the right answer for ties, for no open stores, for repeated stores, and for closing a store
# that is not there.
# It keeps the stores in order and checks only the two next to the house, so each step is fast, even
# with many stores.
# The names are clear, the steps are easy to follow, and the edge cases are handled. SortedList is an
# add-on that does not come with Python, so be ready to say how it works or what you would use without
# it.

def follow_up_2(stores, ops):
    from sortedcontainers import SortedList
    sl = SortedList(stores)
    result = []
    for query, location in ops:
        if query == "open":
            sl.add(location)
        elif query == "close":
            sl.discard(location)
        elif query == "ask":
            if len(sl) == 0:
                result.append(-1)
            else:
                right = sl.bisect_left(location)
                left = right - 1
                if right >= len(sl):
                    result.append(sl[left])
                elif left < 0:
                    result.append(sl[right])
                else:
                    if abs(sl[left] - location) <= abs(sl[right] - location):
                        result.append(sl[left])
                    else:
                        result.append(sl[right])
    return result
