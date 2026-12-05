class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i,v in enumerate(nums):
            a=target-v
            if a in seen:
                return [seen[a],i]
            seen[v]=i
        return []