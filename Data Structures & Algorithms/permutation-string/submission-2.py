class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #check
        #sliding window of length s1,
        #create hashmap of letter frequencies of s1:
        #check the sliding window in s2 against this hashmap every time, return true if true


        if len(s1) > len(s2):
            return False

        freqs = {}
        for char in s1:
            if char in freqs:
                freqs[char] += 1
            else:
                freqs[char] = 1

        currFreqs = {}
        for j in range(len(s1)):
            if s2[j] in currFreqs:
                currFreqs[s2[j]] += 1
            else:
                currFreqs[s2[j]] = 1

        index = len(s1)
        if currFreqs == freqs:
            return True
        for i in range(index, len(s2)):
            if s2[i] in currFreqs:
                currFreqs[s2[i]] += 1
            else:
                currFreqs[s2[i]] = 1
            if currFreqs[s2[i - len(s1)]] > 1:
                currFreqs[s2[i - len(s1)]] -= 1
            else:
                del currFreqs[s2[i - len(s1)]]
            if currFreqs == freqs:
                return True

        return False