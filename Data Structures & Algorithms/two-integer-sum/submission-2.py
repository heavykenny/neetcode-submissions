class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        found = {}
        for k,v in enumerate(nums):
            missing = target - v
            if missing in found:
                return [found[missing], k]
            else:
                found[v] = k
        return []