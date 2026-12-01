class Solution:
    def countGoodNumbers(self, n: int) -> int:
        MOD = 10**9 + 7

        five_pow = pow(5, n // 2, MOD)
        four_pow = pow(4, n // 2, MOD)
        result = (five_pow * four_pow) % MOD

        if n % 2:
            return (result * 5) % MOD

        return result
