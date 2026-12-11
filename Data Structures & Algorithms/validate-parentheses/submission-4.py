class Solution:
    def isValid(self, s: str) -> bool:

        d = {')': '(', ']': '[', '}': '{'}
        stack = []

        for c in s:

            if c in d:

                if len(stack) == 0 or stack[-1] != d[c]:
                    return False

                stack.pop()

            else:
                stack.append(c)

        if len(stack) == 0:
            return True
        else:
            return False