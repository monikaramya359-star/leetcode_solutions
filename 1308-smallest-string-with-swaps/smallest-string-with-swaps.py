class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for a, b in pairs:
            parent[find(a)] = find(b)

        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        for root in groups:
            groups[root].sort(reverse=True)

        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)