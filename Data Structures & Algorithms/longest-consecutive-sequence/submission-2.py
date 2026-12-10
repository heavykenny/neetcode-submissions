class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_max = 0
        set_of_nums = set(nums)
        for num in set_of_nums:
            if num - 1 in set_of_nums:
                 continue
            current = num
            length = 1

            while current + 1 in set_of_nums:
                current += 1
                length += 1

            longest_max = max(longest_max, length)
        
        return longest_max