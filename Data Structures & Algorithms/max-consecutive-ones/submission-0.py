class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l = 0
        res = 0
        for r in range(len(nums)):
            if nums[r] == 0:
                l = r + 1              # run broken; next run starts after this 0
            else:
                res = max(res, r - l + 1)  # length of current run
        return res