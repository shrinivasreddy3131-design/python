
class Solution(object):
    def resultingString(self, s):
        stack = []

        for ch in s:
            if stack and (abs(ord(stack[-1]) - ord(ch)) == 1 or abs(ord(stack[-1]) - ord(ch)) == 25):
                stack.pop()
            else:
                stack.append(ch)

        return "".join(stack)