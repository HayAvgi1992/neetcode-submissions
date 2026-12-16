class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {} # val -> index

        for i, n in enumerate(nums):
            complete = target - n

            if complete in prevMap:
                return [prevMap[complete], i]
            
            prevMap[n] = i