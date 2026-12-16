class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictTarget = {} # val : index
        for i, num in enumerate(nums):
            complete = target - num
            if complete in dictTarget:
                return [dictTarget[complete], i]
                
            dictTarget[num] = i
            
