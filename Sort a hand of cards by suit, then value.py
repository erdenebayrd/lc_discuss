# https://leetcode.com/discuss/post/254200/

# PROBLEM
#
# cards is a list of [suit, value]. Suits are 'C', 'D', 'H', 'S' (in that order) and values are 1 to
# 13. Sort the cards by suit, then by value, in O(n).
# Example: [['H',3],['C',12],['H',1]] -> [['C',12],['H',1],['H',3]].
#
# Added by the app (not the interviewer's words)
# - Can a card appear twice? Yes (several decks).
# - Size? Up to 10^6 cards.
#
# Examples from the app's tests
# solve([["H", 3], ["C", 12], ["H", 1]]) → [["C", 12], ["H", 1], ["H", 3]]
# solve([]) → []
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid hands, even an empty hand, missing suits, and cards that show up more than
# once.
# You must look at each card at least once, so no way can beat O(n); the counts themselves need only
# 52 slots at most.
# The code is clear, uses the right idea, and handles repeat cards well. Small fixes: "sorted_cards"
# holds counts, so "counts" is a better name, and starting all counts at 0 would remove many "if"
# checks.

def solve(cards):
    sorted_cards = {}
    for suit, value in cards:
        if suit not in sorted_cards:
            sorted_cards[suit] = {}
        if value not in sorted_cards[suit]:
            sorted_cards[suit][value] = 0
        sorted_cards[suit][value] += 1

    result = []
    suits = ['C', 'D', 'H', 'S']
    for suit in suits:
        if suit not in sorted_cards:
            continue
        for value in range(1, 14):
            if value not in sorted_cards[suit]:
                continue
            for _ in range(sorted_cards[suit][value]):
                result.append([suit, value])

    return result


# FOLLOW-UP 1
#
# The cards are dealt one at a time. Keep the hand sorted.
#
# Added by the app (not the interviewer's words)
# ops holds ['deal', suit, value] and ['show']. Return the sorted hand for each show.
#
# Examples from the app's tests
# follow_up_1([["deal", "H", 3], ["deal", "C", 12], ["show"], ["deal", "H", 1], ["show"]]) → [[["C", 12], ["H", 3]], [["C", 12], ["H", 1], ["H", 3]]]
# follow_up_1([["deal", "S", 1], ["deal", "D", 13], ["show"]]) → [[["D", 13], ["S", 1]]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: About O(log n) to find the place for each deal, plus a small cost to move some
# cards; O(n) for each show (n = cards in the hand) | Space: O(n) for the hand, plus O(n) for each
# show result
# Best answer: no | Interview: ok
# The order is right and double cards are kept, but each card comes back as a tuple (a fixed pair),
# not a list like [suit, value].
# Each deal must search for the right place, and this gets slower as the hand grows; think about how
# many different cards there can be.
# The code is short and easy to read, but an added library does the hard part, and the name "sl" is
# not clear. Say why the suit letters sort in the right order, and check the type of card you return.

def follow_up_1(ops):
    from sortedcontainers import SortedList
    sl = SortedList()
    result = []
    for op in ops:
        if len(op) == 1:
            result.append(list(sl))
        else:
            _, suit, value = op
            sl.add((suit, value))
    return result
