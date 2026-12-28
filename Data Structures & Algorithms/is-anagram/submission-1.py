from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        di1 = defaultdict(int)
        di2 = defaultdict(int)
        for si in s:
            di1[si] += 1
        for ti in t:
            di2[ti] += 1
        if di1 != di2:
            return False
        for key in di1.keys():
            if di1[key] != di2[key]:
                return False
        return True