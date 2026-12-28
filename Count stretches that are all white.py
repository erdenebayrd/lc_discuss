# https://leetcode.com/discuss/post/499002/

# PROBLEM
#
# colors is a list of 'w' and 'b'. Count the subarrays (non-empty, next-to-each-other runs) that
# contain only 'w'.
# Example: ['w','w','b','w','w','w'] -> 9 (3 from the first run, 6 from the second).
#
# Added by the app (not the interviewer's words)
# - Size? Up to 10^6.
# - Is a single 'w' a stretch? Yes.
#
# Examples from the app's tests
# solve(["w", "w", "b", "w", "w", "w"]) → 9
# solve(["b"]) → 0
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(1)
# Best answer: yes | Interview: strong
# It works for all valid lists, even an empty list, all 'b', or a list that ends in 'w'.
# It looks at each item only once, and any right answer must look at every item.
# The names are clear, the loop is simple, and the last run is not missed. One small thing: the same
# math is written twice, so a short comment or a small helper would make it cleaner.

def solve(colors):
    streak = 0
    result = 0
    for color in colors:
        if color == "w":
            streak += 1
        else:
            result += (streak * (streak + 1)) // 2
            streak = 0

    result += streak * (streak + 1) // 2
    return result
