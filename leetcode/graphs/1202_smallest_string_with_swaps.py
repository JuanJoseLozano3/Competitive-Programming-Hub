class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        n = len(s)
        parent = list(range(n))
        rank = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                px, py = py, px

            parent[py] = px
            rank[px] += rank[py]

        # Construir los componentes conectados
        for a, b in pairs:
            union(a, b)

        # Agrupar las letras por componente
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Ordenar las letras de cada componente
        for root in groups:
            groups[root].sort(reverse=True)

        # Reconstruir la cadena
        ans = []

        for i in range(n):
            root = find(i)
            ans.append(groups[root].pop())

        return ''.join(ans)