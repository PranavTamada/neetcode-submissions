class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        n = len(nums)
        right = n-1
        minEle = nums[0]
        while left <= right:
            if nums[left] < nums[right]:
                minEle = min(minEle, nums[left])
                break
            mid = left + (right-left)//2
            minEle = min(nums[mid],minEle)
            if nums[mid] >= nums[left]:
                left = mid + 1
            else:
                right = mid - 1
        return minEle