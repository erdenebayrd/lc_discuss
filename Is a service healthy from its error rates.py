# https://leetcode.com/discuss/post/1524751/

# PROBLEM
#
# rates[i] is the error rate in minute i. The service is 'unhealthy' if there are k minutes in a row
# that are all above threshold; otherwise it is 'healthy'.
# Example: rates = [1, 5, 6, 7, 2], k = 3, threshold = 4 -> 'unhealthy'.
#
# Added by the app (not the interviewer's words)
# - Is 'above' strict? Yes, rate > threshold.
# - Size? Up to 10^6 minutes.
#
# Examples from the app's tests
# solve([1, 5, 6, 7, 2], 3, 4) → "unhealthy"
# solve([5, 5, 1, 5, 5], 3, 4) → "healthy"
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: ok
# It checks every group of k minutes in a row, uses a strict "above" check, and handles k bigger than
# the list.
# It goes through the list once, and in the worst case you must look at about every minute, so no way
# is faster in big O.
# The code is right, stops early, and has clear names. But it has two loops and repeats the same
# check, so ask yourself if one simple loop could do the job.

def solve(rates, k, threshold):
    n = len(rates)
    if k > n:
        return "healthy"

    count = 0
    for i in range(k):
        count += int(rates[i] > threshold)

    if count == k:
        return "unhealthy"

    for i in range(k, n):
        count += int(rates[i] > threshold)
        count -= int(rates[i - k] > threshold)
        if count == k:
            return "unhealthy"
    return "healthy"


# FOLLOW-UP 1
#
# The rates arrive as a stream. Report the first minute the service turns unhealthy.
#
# Added by the app (not the interviewer's words)
# Return the index of the minute in which the k-th bad minute in a row ends, or -1 if this never
# happens. Minutes are counted from 0.
#
# Examples from the app's tests
# follow_up_1([1, 5, 6, 7, 2], 3, 4) → 3
# follow_up_1([1, 5, 6, 7, 8], 2, 4) → 2
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It gives the right minute for every valid list of rates, and -1 if there is no such minute.
# It keeps just one count, does a small, fixed amount of work per minute, and stores no old rates.
# The code is short and clear, and it stops as soon as it finds the answer. One small weak point: it
# asks for the length of rates first, but a real stream (data that comes in bit by bit) has no known
# length.

def follow_up_1(rates, k, threshold):
    n = len(rates)
    count = 0
    for i in range(n):
        if rates[i] > threshold:
            count += 1
        else:
            count = 0
        if count == k:
            return i
    return -1
