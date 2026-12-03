from collections import deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_items = [[] for _ in range(m)]
        for i in range(n):
            group_items[group[i]].append(i)

        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    item_graph[j].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, nodes):
            queue = deque()

            for node in nodes:
                if indegree[node] == 0:
                    queue.append(node)

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for nxt in graph[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)

            return order

        group_order = topo_sort(group_graph, group_indegree, range(m))

        if len(group_order) != m:
            return []

        answer = []

        for g in group_order:
            items = group_items[g]
            item_order = topo_sort(item_graph, item_indegree, items)

            if len(item_order) != len(items):
                return []

            answer.extend(item_order)

        return answer