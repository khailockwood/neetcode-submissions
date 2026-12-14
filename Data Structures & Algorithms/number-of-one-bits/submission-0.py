class Solution:
    def hammingWeight(self, n: int) -> int:
        ones = 0
        for i in range(31):
            res = 1 << i
            if n & res > 0:
                ones += 1

        return ones
        
