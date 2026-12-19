class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    
    #array nums, int target, return i and j --> nums[i] + nums[j] == target and i!=j

    #return min(index)

    #[3,4,5,6], target = 7 --> [0,1]

        seen = dict()

        for i, n in enumerate(nums):
            diff = target - n #number pair(adding) with n
            if diff in seen:
                return [seen[diff], i]
            seen[n] = i


    
                



        


        
        