class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        current = 0
        for i, ch in enumerate(s):
            current += i - last.get(ch, -1)
            total += current
            last[ch] = i
        return total
        