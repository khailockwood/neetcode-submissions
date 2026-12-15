class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #sort the words
        #create hashmap mapping sorted word : list all the anagrams
        #loop through the hashmap and create our sublists

        sortedWords = []
        for word in strs:
            sortedWords.append("".join(sorted(word)))

        anagrams = {}

        for i in range(len(strs)):
            if sortedWords[i] not in anagrams:
                anagrams[sortedWords[i]] = [strs[i]]

            else:
                anagrams[sortedWords[i]].append(strs[i])

        sublists = []

        for key in anagrams:
            sublists.append(anagrams[key])

        return sublists