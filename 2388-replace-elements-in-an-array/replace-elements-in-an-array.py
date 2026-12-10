
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for x, y in operations:
            index = pos[x]
            nums[index] = y
            pos[y] = index

        return nums
