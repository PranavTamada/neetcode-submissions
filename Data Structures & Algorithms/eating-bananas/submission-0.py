class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        right = max(piles)
        left = 1
        res = float("inf")
        while left <= right:
            mid = left+(right-left)//2
            req = 0
            for pile in piles:
                req += math.ceil(pile/mid)
            if req>h:
                left = mid + 1
            else:
                res = min(mid,res)
                right = mid - 1
        return res

