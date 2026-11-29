class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        #add to substring until we get last instance of that letter
        #hashMap containing index of last position of each letter, check everytime we see a letter
        #dont append at every letter, append when we've passed the last instance of any letter in the current substring
        #options: create an array of all last index for curr substring, loop through eveyr time to find max, append when we've reached max
        #hold a maxIndex, update it with max(maxIndex, lasts[s[i]]), this will keep track of the furthest last index of our current substring

        results = []
        lasts = {}
        
        for i in range(len(s)):
            lasts[s[i]] = i

        currLength = 0
        maxIndex = 0
        for i in range(len(s)):
            currLength += 1
            maxIndex = max(maxIndex, lasts[s[i]])
            if i == maxIndex:
                results.append(currLength)
                currLength = 0
        
        return results
