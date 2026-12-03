class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        topF = {}

        for v in nums:
            topF[v] = topF.get(v, 0) + 1
        ranked = sorted(topF, key=topF.get, reverse=True)
        return ranked[:k]
