class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for n in strs:
            key = "".join(sorted(n))
            if key not in groups:
                groups[key] = []
            groups[key].append(n)
        return list(groups.values())

# time - O(n)
# space - O(n)