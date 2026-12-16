class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicateDict = {}

        for num in nums:
            if num not in duplicateDict:
                duplicateDict[num] = True
            else:
                return True
            
        return False