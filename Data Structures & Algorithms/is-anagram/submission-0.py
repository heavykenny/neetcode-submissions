class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_s = list(s)
        sorted_s.sort()
        sorted_t = list(t)
        sorted_t.sort()

        print(sorted_s, sorted_t)
        return sorted_s == sorted_t
        