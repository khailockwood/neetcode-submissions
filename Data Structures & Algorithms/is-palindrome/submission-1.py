class Solution:
    def isPalindrome(self, s: str) -> bool:
        newString = ""
        for i in range(len(s)):
            if s[i].isalnum():
                newString += s[i]
                
        newString = newString.lower()

        for i in range(len(newString) // 2):
            if newString[i] != newString[len(newString) - 1 - i]:
                return False

        return True