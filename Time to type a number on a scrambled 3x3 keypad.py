# https://leetcode.com/discuss/post/844206/

# PROBLEM
#
# A keypad has the digits 1-9 placed on a 3x3 grid. The layout is given as a 9-letter string keypad,
# read row by row (the first 3 letters are the top row). Your finger starts on the first digit you
# type, so the first press takes 0 seconds. After that, moving from one key to a key next to it (up,
# down, left, right or diagonal) takes 1 second, staying on the same key takes 0 seconds, and you may
# move step by step, so moving to a key two steps away takes 2 seconds.
# Return the total time to type the string s.
# Example: keypad = "923857614", s = "4236" -> 5. The grid is 9 2 3 / 8 5 7 / 6 1 4. 4 to 2 takes 2, 2
# to 3 takes 1, 3 to 6 takes 2.
#
# Added by the app (not the interviewer's words)
# - keypad is a permutation of 1-9.
# - Typing a key itself takes no time; only moving counts (assumed from the post's examples).
#
# Examples from the app's tests
# solve("923857614", "4236") → 5
# solve("123456789", "349885") → 6

def solve(keypad, s):
    pos = {}
    for i in range(9):
        row = i // 3
        col = i % 3
        digit = int(keypad[i])
        pos[digit] = (row, col)

    def dist(prev_digit: int, current_digit: int) -> int:
        row_diff = abs(pos[prev_digit][0] - pos[current_digit][0])
        col_diff = abs(pos[prev_digit][1] - pos[current_digit][1])
        return max(row_diff, col_diff)

    prev = None
    cost = 0
    for ch in s:
        if prev is not None:
            cost += dist(prev, int(ch))
        prev = int(ch)
    return cost


# FOLLOW-UP 1
#
# The keypad is n x n with n^2 symbols.
#
# Added by the app (not the interviewer's words)
# The keypad is now n x n, given as a string of n * n different symbols read row by row. Moves are the
# same (diagonals allowed). Return the total time to type s.
#
# Examples from the app's tests
# follow_up_1(3, "923857614", "4236") → 5
# follow_up_1(4, "abcdefghijklmnop", "ap") → 3

def follow_up_1(n, keypad, s):
    pos = {}
    for i in range(n * n):
        row = i // n
        col = i % n
        pos[keypad[i]] = (row, col)

    def dist(prev: str, curr: str) -> int:
        row_diff = abs(pos[prev][0] - pos[curr][0])
        col_diff = abs(pos[prev][1] - pos[curr][1])
        return max(row_diff, col_diff)

    prev = None
    cost = 0
    for ch in s:
        if prev is not None:
            cost += dist(prev, ch)
        prev = ch
    return cost


# FOLLOW-UP 2
#
# Moving diagonally is not allowed.
#
# Added by the app (not the interviewer's words)
# Moving diagonally is not allowed now, so each step goes up, down, left or right. Return the total
# time.
#
# Examples from the app's tests
# follow_up_2("923857614", "4236") → 8
# follow_up_2("123456789", "19") → 4

def follow_up_2(keypad, s):
    pos = {}
    for i in range(9):
        row = i // 3
        col = i % 3
        digit = int(keypad[i])
        pos[digit] = (row, col)

    def dist(prev_digit: int, current_digit: int) -> int:
        row_diff = abs(pos[prev_digit][0] - pos[current_digit][0])
        col_diff = abs(pos[prev_digit][1] - pos[current_digit][1])
        return row_diff + col_diff

    prev = None
    cost = 0
    for ch in s:
        if prev is not None:
            cost += dist(prev, int(ch))
        prev = int(ch)
    return cost
