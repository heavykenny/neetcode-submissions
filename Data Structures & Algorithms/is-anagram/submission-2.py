# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(s) != len(t):
#             return False
#         sortedS = sorted(s)
#         sortedT = sorted(t)

#         return sortedS == sortedT

# # time = O(n log n)
# # space = O(n)


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = {}
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1
        for ch in t:
            counts[ch] = counts.get(ch, 0) - 1

        for v in counts.values():
            if v != 0:
                return False
        return True

# time = O(n)
# space = O(n)
