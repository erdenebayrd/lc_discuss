# https://leetcode.com/discuss/post/6089146/

# PROBLEM
#
# Given a list of N videos, each with k tags, find all similar videos for a given video i among videos
# 0 to i − 1. Two videos are similar if they share at least one tag. N is much bigger than k.
#
# Added by the app (not the interviewer's words)
# - Return the indexes in increasing order, without repeats.
# - Tags are strings.
# - There will be many queries on the same list.
# - solve(videos, i): videos[j] is the list of tags of video j. Return the list of indexes.
#
# Examples from the app's tests
# solve([["cat", "dog"], ["car"], ["dog", "sun"], ["car", "cat"]], 3) → [0, 1]
# solve([["cat", "dog"], ["car"], ["dog", "sun"], ["car", "cat"]], 2) → [0]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(i * k) per query, which is O(N * k) at worst | Space: O(k) extra, plus the
# result list
# Best answer: no | Interview: ok
# It checks each earlier video once and stops at the first shared tag, so the list is in order with no
# repeats.
# Each query looks at all earlier videos again, even those that share no tag, and this is slow when
# there are many queries on the same list.
# The code is short and clear, with good names, a set for fast checks, and an early stop. But it does
# not use the hint that there will be many queries on the same list.

def solve(videos, i):
    tags = set(videos[i])
    result = []
    for j in range(i):
        for tag in videos[j]:
            if tag in tags:
                result.append(j)
                break
    return result


# FOLLOW-UP 1
#
# Videos arrive one by one; answer for each new video as it comes.
#
# Added by the app (not the interviewer's words)
# videos holds the tags of each video (no tag twice), in the order in which they come. Return for each
# video the list of the earlier similar ones, indexes from small to large.
#
# Examples from the app's tests
# follow_up_1([["cat", "dog"], ["car"], ["dog", "sun"], ["car", "cat"]]) → [[], [], [0], [0, 1]]
# follow_up_1([["a", "b"], ["a", "b"]]) → [[], [0]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: For one video: O(L + R log R), where L is the total length of its tag lists and
# R is the number of similar videos found. For all N videos, worst case: O(N^2 * (k + log N)), when
# most videos share tags. | Space: O(N * k) for the map from tags to videos, plus the answers, which
# can grow to O(N^2) in the worst case.
# Best answer: yes | Interview: strong
# It looks up old videos first and adds the new one after, so a video never finds itself; videos with
# no tags work too.
# It uses the same idea and has the same big O as the best known way: it only looks at videos that
# share a tag.
# The code is short, clear, and does the steps in the right order. Small fixes: the name "indices"
# could say more, "enumerate" (a loop that gives index and item) is neater, and the import of
# defaultdict is not shown in the code.

def follow_up_1(videos):
    indices = defaultdict(set)
    result = []
    for i in range(len(videos)):
        current = set()
        tags = videos[i]
        for tag in tags:
            current |= indices[tag]
        for tag in tags:
            indices[tag].add(i)
        result.append(sorted(current))
    return result


# FOLLOW-UP 2
#
# Rank the similar videos by how many tags they share.
#
# Added by the app (not the interviewer's words)
# Return pairs [video, number of shared tags] for the videos 0 to i - 1 that share at least one tag
# with video i: the most shared tags first, on a tie the smaller index.
#
# Examples from the app's tests
# follow_up_2([["cat", "dog"], ["car"], ["dog", "sun"], ["car", "cat", "dog"]], 3) → [[0, 2], [1, 1], [2, 1]]
# follow_up_2([["a"], ["a"], ["a"]], 1) → [[0, 1]]
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(i * k + s log s), where s is the number of similar videos | Space: O(k + s)
# Best answer: no | Interview: ok
# It counts shared tags the right way, and it sorts by most shared first, then by smaller index.
# Each question looks at all earlier videos again, even those that share no tag, and this is slow when
# there are many questions.
# The code is short, clear and handles empty cases well. But the time note leaves out the sort, the
# name "length" could be clearer, and no work is saved for the next question.

def follow_up_2(videos, i):
    # time: O(i * len(videos[j])) where i is given as input, j is all indices lower than i including 0
    i_tags = set(videos[i])
    shared = []
    for j in range(i):
        j_tags = set(videos[j])
        length = len(i_tags & j_tags)
        if length > 0:
            shared.append((-length, j))
    shared.sort()
    shared = [[j, -length] for length, j in shared]
    return shared
