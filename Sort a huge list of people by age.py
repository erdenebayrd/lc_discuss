# https://www.geeksforgeeks.org/interview-experiences/google-interview-experience/

# PROBLEM
#
# people is a list of [name, age], with ages from 0 to 150. Sort it by age, keeping the original order
# for equal ages, in O(n) time.
# Example: [['A',30],['B',5],['C',30]] -> [['B',5],['A',30],['C',30]].
#
# Added by the app (not the interviewer's words)
# - Can I use a normal sort? It works, but aim for O(n) since ages are few.
# - Size? Up to 10^9 people in the real question; assume it fits in memory here.
#
# Examples from the app's tests
# solve([["A", 30], ["B", 5], ["C", 30]]) → [["B", 5], ["A", 30], ["C", 30]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# It works for all ages from 0 to 150, keeps the first order for equal ages, and handles an empty
# list.
# You must look at each person at least once, so no way can beat O(n) time.
# The code is short, clear, and has good names. But it keeps extra lists that grow and makes a new
# pair for each person, so for a huge list, think about how to use less memory.

def solve(people):
    ages = defaultdict(list)
    for name, age in people:
        ages[age].append(name)

    result = []
    for age in range(151):
        for name in ages[age]:
            result.append([name, age])
    return result
