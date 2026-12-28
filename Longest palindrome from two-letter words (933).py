# https://leetcode.com/discuss/post/4130644/

# PROBLEM
#
# You get a list of two-letter words (lowercase). Pick some of them, each at most once, and join them
# in any order to make the longest palindrome you can. Return its length (0 if none).
# Example: ['ck','kc','ho','kc'] -> 4 ('ckkc').
#
# Added by the app (not the interviewer's words)
# - Can a word be used twice? Only as many times as it appears.
# - Are the words always 2 letters? Yes.
#
# Examples from the app's tests
# solve(["ck", "kc", "ho", "kc"]) → 4
# solve(["lc", "cl", "gg"]) → 6
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: ok
# It counts each pair the right way, and it adds at most one double word, like "aa", in the middle.
# You must read each word at least once, and this code goes through the list just once to count the
# words.
# The code is short and easy to follow, but "flag" is a vague name, and a short note should say why
# one part adds 2 and not 4. It also took 3 submits, so test small cases by hand first, and show the
# import line for Counter (the tool that counts words).

def solve(words):
    result = 0
    count = Counter(words)

    flag = False
    for word in count:
        if word[0] == word[1]:
            result += (count[word] // 2) * 4
            if count[word] & 1 and flag is False:
                result += 2
                flag = True
        else:
            if word[::-1] in count:
                freq = min(count[word], count[word[::-1]])
                result += freq * 2

    return result


# FOLLOW-UP 1
#
# Return one such palindrome.
#
# Added by the app (not the interviewer's words)
# Return one longest palindrome as a string. If there are several, any one is right. Return an empty
# string if there is none.
#
# Examples from the app's tests
# follow_up_1(["ck", "kc", "ho", "kc"]) → "ckkc"
# follow_up_1(["ab", "ba", "cc"]) → "abccba"
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, even an empty list, many copies of a word, or words like "aa" left
# over.
# It uses the same idea as the best answer: count the words, build the left half, then mirror it.
# The code is short and easy to read, and adding one letter before the mirror step is a neat way to
# make the middle. Small fixes: "result" is first a list and then a string, so a name like "half"
# would be clearer, and a short note on the middle step would help.

def follow_up_1(words):
    result = []
    count = Counter(words)

    for word in count:
        if word[0] == word[1]:
            result.extend([word] * (count[word] // 2))
            count[word] = count[word] & 1
        else:
            if word[::-1] in count:
                freq = min(count[word], count[word[::-1]])
                result.extend([word] * freq)
                count[word] -= freq
                count[word[::-1]] -= freq

    for word in count:
        if word[0] == word[1] and count[word] == 1:
            result.append(word[0])
            break

    result = "".join(result)
    result = result + result[::-1]
    return result
