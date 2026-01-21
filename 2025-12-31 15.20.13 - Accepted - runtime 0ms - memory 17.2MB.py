class Solution:
    def checkDivisibility(self, n: int) -> bool:
        digit_sum = sum(int(d) for d in str(n))
        digit_product = 1
        for d in str(n):
            digit_product *= int(d)
        return n % (digit_sum + digit_product) == 0