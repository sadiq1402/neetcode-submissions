class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        counts = Counter(nums)
        dict_counts = dict(counts)
        sorted_dict_counts = dict(sorted(dict_counts.items(), key=lambda item: item[1], reverse=True))
        sorted_list = list(sorted_dict_counts.keys())
        return sorted_list[:k]