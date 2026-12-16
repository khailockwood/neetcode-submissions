class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #sliding window: loop through each char, if not dup, add it to window, if duplicate: remove old duplicate, start window from right after where old duplicate was:
        #our sliding window will be a hashmap mapping char: index, so we can easily remove old duplicate, start window after it's index


        maxLength = 0
        left = 0
        indexMap = {}

        for i in range(len(s)):
            if s[i] not in indexMap:
                indexMap[s[i]] = i
            else:
                left = max(left, indexMap[s[i]] + 1)
                indexMap[s[i]] = i

            if (i - left) + 1 > maxLength:
                maxLength = (i - left) + 1

        return maxLength
