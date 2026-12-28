class Solution:
    def isValid(self, s: str) -> bool:
        open_b = ['(','[','{']
        close_b = [')',']','}']
        bd = {}
        for i in range(3):
            bd[close_b[i]] = open_b[i] 
        print(bd)
        stack = []
        for b in s:
            if not stack:
                if b in open_b:
                    stack.append(b)
                else:
                    return False
                continue
            if b in open_b:
                stack.append(b)
            else:
                if bd[b] == stack[-1]:
                    stack.pop()
                else:
                    return False
        return not stack