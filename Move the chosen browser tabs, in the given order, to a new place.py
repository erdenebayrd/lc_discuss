# https://leetcode.com/discuss/post/1811946/

# PROBLEM
#
# A browser window has tabs in a list. Every tab has its own number. The user picks some tabs and
# drops them at one place.
# You get the list tabs, a place index, and the list order with the picked tabs. Take the picked tabs
# out of tabs. Then put them back as one block, in the same order as they stand in order, so that the
# first one is at place index of the new list (places start at 0). The other tabs keep their old
# order. Return the new list.
# Example: tabs = [2,4,5,6,7,9,3], index = 2, order = [7,2,9] -> [4,5,7,2,9,6,3].
#
# Added by the app (not the interviewer's words)
# - No number is in tabs twice.
# - Every tab in order is also in tabs.
# - There is always a right answer: index is never too big for the block to fit.
# - Assumed (the post does not say it): order can be empty. Then nothing changes.
#
# Examples from the app's tests
# solve([2, 4, 5, 6, 7, 9, 3], 2, [7, 2, 9]) → [4, 5, 7, 2, 9, 6, 3]
# solve([1, 2, 3, 4], 0, [4]) → [4, 1, 2, 3]

def solve(tabs, index, order):
    if not order:
        return tabs

    seen = set(order)
    current = []
    for tab in tabs:
        if tab not in seen:
            current.append(tab)

    return current[:index] + order + current[index:]
