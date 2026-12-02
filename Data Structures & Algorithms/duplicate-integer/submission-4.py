class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        val = []
        for i in range(len(nums)):
            if nums[i] in val:
                return True
            else:
                val.append(nums[i])
        return False
        