class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            a = find(a)
            b = find(b)

            if a == b:
                return

            if size[a] < size[b]:
                a, b = b, a

            parent[b] = a
            size[a] += size[b]

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(s[i])

        for group in groups.values():
            group.sort(reverse=True)

        result = []

        for i in range(n):
            result.append(groups[find(i)].pop())

        return "".join(result)