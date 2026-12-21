
from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        def get_options(s, i):
            result = []

            for length in range(1, 4):
                part = s[i:i + length]

                if len(part) != length or not part.isdigit():
                    break

                sums = set()

                def generate(pos, total):
                    if pos == len(part):
                        sums.add(total)
                        return

                    for end in range(pos + 1, len(part) + 1):
                        generate(end, total + int(part[pos:end]))

                generate(0, 0)

                for value in sums:
                    result.append((length, value))

            return result

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                for length, value in get_options(s1, i):
                    if dfs(i + length, j, diff + value):
                        return True

            elif j < m and s2[j].isdigit():
                for length, value in get_options(s2, j):
                    if dfs(i, j + length, diff - value):
                        return True

            elif diff > 0:
                if j < m:
                    return dfs(i, j + 1, diff - 1)

            elif diff < 0:
                if i < n:
                    return dfs(i + 1, j, diff + 1)

            else:
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
