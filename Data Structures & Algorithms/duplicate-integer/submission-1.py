class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = 0
        for num1 in range(len(nums)): # [1,2,3,3]
            for num2 in range(len(nums)): # [1,2,3,3]
                if nums[num1] == nums[num2]:
                    count = count + 1
            if count > 1:
                print(count)
                return True
            else:
                count = 0
        return False

        # O(n^2)
