class Solution:
    def isValid(self, s: str) -> bool:
        d = {')': '(', ']': '[', '}': '{'}
        stack = []

        for c in s:
            if c in d:                                  # closing bracket
                if not stack or stack[-1] != d[c]:
                    return False
                stack.pop()
            else:                                       # opening bracket
                stack.append(c)

        return not stack