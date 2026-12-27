
class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        s = set()

        for i in bulbs:
            if i in s:
                s.remove(i)
            else:
                s.add(i)

        return sorted(s)
