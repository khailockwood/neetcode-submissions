class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for string in strs:
            encoded += f"{len(string)}#{string}"
        return encoded
    def decode(self, s: str) -> List[str]:
        #loop until we find a #, we know the length of the string because of digits before, splice that length
        decoded = []
        i = 0
        while i < len(s):
            j = s.find('#', i) #find next index of #
            currLength = int(s[i:j])
            currString = s[j + 1 : j + 1 + currLength]
            decoded.append(currString)
            i = j + 1 + currLength

        return decoded