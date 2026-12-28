# https://leetcode.com/discuss/post/6973035/

# PROBLEM
#
# events is a list of [time, name], sorted by time. Return [name, times] where name is the event that
# happens most often and times lists its times in order. On a tie, pick the name that comes first in
# alphabetical order.
# Example: [[1,'login'],[2,'click'],[3,'login'],[5,'click'],[7,'login']] -> ['login', [1, 3, 7]].
#
# Added by the app (not the interviewer's words)
# - Can the list be empty? No.
# - Can two events share a time? Yes.
#
# Examples from the app's tests
# solve([[1, "login"], [2, "click"], [3, "login"], [5, "click"], [7, "login"]]) → ["login", [1, 3, 7]]
# solve([[1, "b"], [2, "a"]]) → ["a", [2]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, and it handles ties and shared times well.
# You must look at each event at least once, so no code can grow slower than O(n).
# The names are mostly clear, the steps are easy to follow, and ties are handled well. Small fixes:
# show the import line for defaultdict (a dict that makes a new list for each new key), use a clearer
# name than "length", and drop the empty check, as the list is never empty.

def solve(events):
    if not events:
        return []

    events_by_name = defaultdict(list)
    for time, name in events:
        events_by_name[name].append(time)

    length = 0
    for name in events_by_name:
        length = max(length, len(events_by_name[name]))

    lowest_name = None
    for name in events_by_name:
        if length == len(events_by_name[name]):
            if lowest_name is None or name < lowest_name:
                lowest_name = name
    return [lowest_name, events_by_name[lowest_name]]


# FOLLOW-UP 1
#
# The events come one at a time. After each event, report the most frequent one among the last N
# events.
#
# Added by the app (not the interviewer's words)
# names holds the events in order. Return one name for each event. While there are fewer than N
# events, use all of them. On a tie, take the name that comes first in alphabetical order.
#
# Examples from the app's tests
# follow_up_1(["login", "click", "login", "click", "click"], 3) → ["login", "click", "login", "click", "click"]
# follow_up_1(["a", "a", "b", "b", "c"], 3) → ["a", "a", "a", "b", "b"]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n log n) | Space: O(n)
# Best answer: yes | Interview: ok
# It gives the right name after each event, also on ties and when N is 1.
# Each event needs only a few quick changes to a sorted list, so it is as good as the best known way.
# The idea is clear and names with a count of 0 are taken out, but names[i] and names[i - N] are
# written many times, and "prev" is used for two things. SortedList is not built into Python, so be
# ready to say how it works or to solve it without it.

def follow_up_1(names, N):
    from sortedcontainers import SortedList
    sl = SortedList()
    freq = Counter()
    result = []
    for i in range(len(names)):
        if i >= N: # remove one
            prev = (-freq[names[i - N]], names[i - N])
            sl.remove(prev)
            freq[names[i - N]] -= 1
            if freq[names[i - N]] != 0:
                sl.add((-freq[names[i - N]], names[i - N]))

        prev = (-freq[names[i]], names[i])
        if prev in sl:
            sl.remove(prev)

        freq[names[i]] += 1
        sl.add((-freq[names[i]], names[i]))
        result.append(sl[0][-1])
    return result
