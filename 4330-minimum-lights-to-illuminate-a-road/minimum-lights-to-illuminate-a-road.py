
class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])

                d[l] += 1
                d[r + 1] -= 1

        for i in range(1, n):
            d[i] += d[i - 1]

        ans = 0
        i = 0

        while i < n:
            if d[i] == 0:
                ans += 1
                i += 3
            else:
                i += 1

        return ans
