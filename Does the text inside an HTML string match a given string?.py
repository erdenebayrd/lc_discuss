# https://leetcode.com/discuss/post/5435413/

# PROBLEM
#
# Given a string with HTML tags and a string comparison, check if the text of the HTML (everything
# outside the tags) is the same as comparison.
#
# Added by the app (not the interviewer's words)
# - A tag is everything from "<" to the next ">".
# - Do not decode entities like &amp; for now.
# - Return true or false.
# - solve(html, comparison). Spaces count as text too.
#
# Examples from the app's tests
# solve("<b>Hi</b> <i>there</i>", "Hi there") → true
# solve("<p>a<br>b</p>", "ab") → true
#
# CLAUDE'S MEASURE
# Correct: yes | Time: O(n) | Space: O(n)
# Best answer: yes | Interview: strong
# It works for all valid inputs, even when a ">" is outside a tag or a "<" is inside one.
# You read each character once, so the time is the best, but think about whether you need to save all
# the text.
# The code is short, the names are clear, and odd cases work. Small fixes: write "not is_tag" or just
# "else", and try to use less memory.

def solve(html, comparison):
    is_tag = False
    text = []
    for ch in html:
        if ch == "<":
            is_tag = True
        elif ch == ">" and is_tag:
            is_tag = False
        elif is_tag is False:
            text.append(ch)
    return "".join(text) == comparison
