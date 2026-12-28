# https://leetcode.com/discuss/post/4181496/

# PROBLEM
#
# A time is written "HH:MM" in 24-hour format (00:00 to 23:59). Some digits are replaced by "?". Count
# how many real times fit the pattern.
# Examples: "2?:45" -> 4, "?9:32" -> 2, "0?:?0" -> 60, "?4:0?" -> 20, "29:01" -> 0.
#
# Added by the app (not the interviewer's words)
# - 24-hour clock, from 00:00 to 23:59.
# - Each ? is one digit 0 to 9.
# - A pattern with no ? counts 1 if it is a real time, else 0.
#
# Examples from the app's tests
# solve("2?:45") → 4
# solve("?9:32") → 2
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(1) | Space: O(1)
# Best answer: yes | Interview: ok
# It gives the right count for every kind of hour and minute pattern, and for bad times like "29:01".
# It does a small, fixed number of checks, so no code can grow slower than this.
# You split hour and minute well, and you handle bad times early. But there are many if checks and
# fixed numbers, and "hour", "minute" and "count" are reused for new things, so use new names like
# "hour_count" and small helper functions.

def solve(t):
    hour, minute = t.split(":")
    """
        hour
        0: 0 - 9
        1: 0 - 9
        2: 0 - 3

        minute
        0: 0 - 9
        1: 0 - 9
        2: 0 - 9
        3: 0 - 9
        4: 0 - 9
        5: 0 - 9
    """
    if hour[0] != "?":
        if not 0 <= int(hour[0]) <= 2:
            return 0
        if int(hour[0]) == 2 and hour[1] != "?" and int(hour[1]) > 3:
            return 0

    if minute[0] != "?" and int(minute[0]) > 5:
        return 0

    count = 1
    if hour == "??":
        count = 24
    elif hour[0] == "?":
        if 0 <= int(hour[1]) <= 3:
            count = 3
        else:
            count = 2
    elif hour[1] == "?":
        if 0 <= int(hour[0]) <= 1:
            count = 10
        else:
            count = 4

    hour = count
    count = 1
    if minute == "??":
        count = 60
    elif minute[0] == "?":
        count = 6
    elif minute[1] == "?":
        count = 10
    minute = count

    return hour * minute
