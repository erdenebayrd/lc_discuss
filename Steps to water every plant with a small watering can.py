# https://leetcode.com/discuss/post/356449/

# PROBLEM
#
# Plants stand in a row at positions 0, 1, ..., n-1, and the water tap is at position -1. plants[i] is
# how much water plant i needs, and the can holds capacity units. Water the plants from left to right.
# Water each plant in one go; if the can does not have enough water for the next plant, walk back to
# the tap, refill completely, and walk back. Each move of one position is one step. Return the total
# steps.
# Example: plants = [2,4,5,1,2], capacity = 6 -> 17
# Water plants 0 and 1 (2 steps), go back to refill (2 steps), walk to plant 2 and water plants 2 and
# 3 (4 steps), go back (4 steps), walk to plant 4 (5 steps): 2 + 2 + 4 + 4 + 5 = 17.
#
# Added by the app (not the interviewer's words)
# - capacity is at least the largest plant.
# - You start at the tap with a full can.
# - You do not need to walk back after the last plant.
#
# Examples from the app's tests
# solve([2, 4, 5, 1, 2], 6) → 17
# solve([1, 1, 1, 4, 2, 3], 4) → 30

def solve(plants, capacity):
    n = len(plants)
    cost = 0
    current = capacity
    for i in range(n):
        if current >= plants[i]:
            current -= plants[i]
            cost += 1
        else:
            cost += 2 * i + 1
            current = capacity - plants[i]
    return cost
