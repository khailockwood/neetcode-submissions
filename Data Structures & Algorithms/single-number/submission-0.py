class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        #brute force: create a hashmap mapping num to frequency, remove that number if we see it again
        #problem -> O(n) extra space (hold the hashmap)
        #optimal: xor each number to each other, nums with pairs will cancel each other out, left with the single number xor with 0 which = 0 

        result = 0
        for num in nums:
            result ^= num

        return result