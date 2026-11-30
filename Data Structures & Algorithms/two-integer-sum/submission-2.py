class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i,x in enumerate(nums):
            j=target-x
            if j in seen:
                return [seen[j],i]
            seen[x]=i
        return []