class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        from collections import Counter
        counts = sorted(Counter(s).values())
        return sum(counts[:max(0, len(counts) - k)])
        