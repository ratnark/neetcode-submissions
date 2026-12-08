class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(c.lower() for c in s if c.isalnum())
        s = s.replace(" ","")
        # s = s.lower()
        y  = s[::-1]
        return s == y