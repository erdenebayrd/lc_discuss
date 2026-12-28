# https://leetcode.com/discuss/post/1358031/

# PROBLEM
#
# A rule table has rows of the form (pattern, value). A pattern is a list of k fields; each field is a
# fixed word or "*" (which matches anything). An input is a list of k words; a rule matches it when
# every field is "*" or equal to the input's word.
# The table is ambiguous if some input is matched by two rules that have different values. Return True
# if the table is ambiguous.
# Example: [(["a","*"], 1), (["*","b"], 2)] -> True (input ["a","b"] matches both).
# Example: [(["a","*"], 1), (["b","*"], 2), (["a","c"], 1)] -> False.
#
# Added by the app (not the interviewer's words)
# - Two rules with the same value never cause ambiguity.
# - Inputs can be any words, not only words seen in the table.
#
# Examples from the app's tests
# solve([[["a", "*"], 1], [["*", "b"], 2]]) → true
# solve([[["a", "*"], 1], [["b", "*"], 2], [["a", "c"], 1]]) → false

def solve(rules):
    n = len(rules)
    for i in range(n):
        pattern1, value1 = rules[i]
        for j in range(i + 1, n):
            pattern2, value2 = rules[j]
            if value1 == value2:
                continue
            for k in range(len(pattern1)):
                if pattern1[k] == "*" or pattern2[k] == "*" or pattern1[k] == pattern2[k]:
                    continue
                break
            else:
                return True
    return False


# Follow-up 1: Return one input that shows the ambiguity.
# Return one input (a list of k words) that two rules with different values both match, or
# [] if the table is not ambiguous. Any such input is accepted.
def follow_up_1(rules):
    n = len(rules)
    for i in range(n):
        pattern1, value1 = rules[i]
        for j in range(i + 1, n):
            pattern2, value2 = rules[j]
            if value1 == value2:
                continue
            for k in range(len(pattern1)):
                if pattern1[k] == "*" or pattern2[k] == "*" or pattern1[k] == pattern2[k]:
                    continue
                break
            else:
                result = []
                for k in range(len(pattern1)):
                    if pattern1[k] == "*" and pattern2[k] == "*":
                        result.append("a")
                    elif pattern1[k] == "*":
                        result.append(pattern2[k])
                    else:
                        result.append(pattern1[k])
                return result

    return []


# Follow-up 2: A more specific rule (fewer stars) wins over a less specific one; when is the table still ambiguous?
# Now the rule with the fewest stars wins. The table is ambiguous only if, for some input,
# the matching rules with the fewest stars have different values. Return True or False.
def follow_up_2(rules):
    inf = float('inf')
    fewest_stars = inf
    rules_with_stars = []
    for patterns, value in rules:
        stars = 0
        for pattern in patterns:
            if pattern == "*":
                stars += 1
        fewest_stars = min(fewest_stars, stars)
        rules_with_stars.append((patterns, value, stars))
    updated_rules = []
    for patterns, value, stars in rules_with_stars:
        if stars == fewest_stars:
            updated_rules.append((patterns, value))

    n = len(updated_rules)
    for i in range(n):
        patterns1, value1 = updated_rules[i]
        for j in range(i + 1, n):
            patterns2, value2 = updated_rules[j]
            if value1 == value2:
                continue

            for k in range(len(patterns1)):
                if patterns1[k] == "*" or patterns2[k] == "*" or patterns1[k] == patterns2[k]:
                    continue
                break
            else:
                return True
    return False
