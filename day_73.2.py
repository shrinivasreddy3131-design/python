
class Solution(object):
    def reverse(self, x):
        sign = -1 if x < 0 else 1
        x = abs(x)

        rev = 0

        while x > 0:
            digit = x % 10

            if rev > (2**31 - 1 - digit) // 10:
                return 0

            rev = rev * 10 + digit
            x = x // 10

        return rev * sign