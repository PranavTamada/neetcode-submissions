class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cf = defaultdict(int)
        left = 0
        right = 0
        n = len(s)
        maxlen = 0
        if n <= 1:
            return n
        while right < n:
            cf[s[right]] += 1
            while cf[s[right]] > 1:
                cf[s[left]] -= 1
                left += 1
            maxlen = max(maxlen, right-left+1)
            right += 1
        return maxlen