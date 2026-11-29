
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        a = abs(dividend)
        b = abs(divisor)

        quotient = 0

        for i in range(31, -1, -1):
            if (b << i) <= a:
                a -= (b << i)
                quotient += (1 << i)

        if (dividend < 0) != (divisor < 0):
            quotient = -quotient

        return min(max(quotient, -2**31), 2**31 - 1)
