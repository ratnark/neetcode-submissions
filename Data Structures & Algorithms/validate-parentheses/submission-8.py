class Solution:
    def isValid(self, s: str) -> bool:
        d = {')': '(', ']': '[', '}': '{'}
        stack = []
        
        for i in s: 
            if i in d:
                if len(stack)==0 or  stack[-1] != d[i]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        if len(stack) == 0:
            return True
        else:
            return False
