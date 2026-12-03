from collections import deque, defaultdict

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]

        itemDegree = [0] * n
        groupDegree = [0] * m

        for i in range(n):
            for j in beforeItems[i]:
                itemGraph[j].append(i)
                itemDegree[i] += 1

                if group[i] != group[j]:
                    groupGraph[group[j]].append(group[i])
                    groupDegree[group[i]] += 1

        def topoSort(graph, degree, size):
            q = deque(i for i in range(size) if degree[i] == 0)
            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    degree[nei] -= 1

                    if degree[nei] == 0:
                        q.append(nei)

            return order if len(order) == size else []

        itemOrder = topoSort(itemGraph, itemDegree, n)
        groupOrder = topoSort(groupGraph, groupDegree, m)

        if not itemOrder or not groupOrder:
            return []

        groupedItems = defaultdict(list)

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        ans = []

        for g in groupOrder:
            ans.extend(groupedItems[g])

        return ans