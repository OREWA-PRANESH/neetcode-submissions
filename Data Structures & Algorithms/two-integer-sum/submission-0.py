class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}
        for i,n in enumerate(nums):
            d = target - n
            if d in count:
                return [count[d],i]
            count[n]=i
        return