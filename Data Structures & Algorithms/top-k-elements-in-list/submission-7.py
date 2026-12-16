class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums) + 1)]
        counter = {} # 1:1 2:2 3:3
        result = []

        for num in nums:
            counter[num]  = counter.get(num, 0) + 1

        for num, rep in counter.items():
            freq[rep].append(num)

        for i in range(len(freq) -1 , 0, -1):
            for num in freq[i]:
                result.append(num)
                if len(result) == k:
                     return result
            
           