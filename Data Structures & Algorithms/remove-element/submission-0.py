class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #give an integer array nums and integer val, remove all occurences of val in nums

        #two sum
        l = 0
        for r in range(len(nums)):
            if nums[r] != val:
                nums[l] = nums[r]
                l += 1
        return l

        
