
class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        j0 = 0
        j1 = 0

        for ch in t:
            prev0 = j0
            prev1 = j1

            # Match without using replacement
            if prev0 < n and s[prev0] == ch:
                j0 = prev0 + 1

            # Match after replacement has been used
            if prev1 < n and s[prev1] == ch:
                j1 = max(j1, prev1 + 1)

            # Use the one allowed replacement
            if prev0 < n:
                j1 = max(j1, prev0 + 1)

        return j0 == n or j1 == n
