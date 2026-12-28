class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sublen = len(s1)
        left = 0
        Counter1 = Counter(s1)
        for right in range(sublen,len(s2)+1):
            if Counter(s2[left:right]) == Counter1:
                return True
            left += 1
        return False