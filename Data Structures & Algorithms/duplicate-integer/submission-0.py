class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         count = Counter(nums)
        #  print(count)
         for n, p in count.items():
            # print(n,p)
            if p > 1:
                return True

         return False
