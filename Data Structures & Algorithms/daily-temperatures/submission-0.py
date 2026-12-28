class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n=len(temperatures)
        out = [0]*n
        if n == 1:
            return [0]
        for t in range(n):
            temp = temperatures[t]
            if not stack:
                stack.append(t)
                continue
            if temp<temperatures[stack[-1]]:
                stack.append(t)
                continue
            while stack and temp > temperatures[stack[-1]]:
                out[stack[-1]] = t - stack[-1]
                stack.pop()
            stack.append(t)
        return out
            
