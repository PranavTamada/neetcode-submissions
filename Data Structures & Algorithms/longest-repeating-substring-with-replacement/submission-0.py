class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxlen = 0
        n = len(s)
        charset = set(s)
        for ch in charset:
            count = 0
            l = 0
            for r in range(n):
                if ch == s[r]:
                    count += 1
                while l <=  r and (r-l+1) - count > k:
                    if ch == s[l]:
                        count -= 1
                    l += 1
                maxlen = max(maxlen,(r-l+1))
        return maxlen