
import heapq

class Solution:

    def find(self, padre, x):
        if padre[x] != x:
            padre[x] = self.find(padre, padre[x])
        return padre[x]

    def union(self, padre, x, y):
        p1 = self.find(padre, x)
        p2 = self.find(padre, y)

        if p1 == p2:
            return False

        padre[p1] = p2
        return True

    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        l = []
        t = len(points)
        padre = [i for i in range(t)]

        for i in range(t):
            for j in range(i+1, t):
                cal = abs(points[i][0]-points[j][0]) + abs(points[i][1]-points[j][1])
                heapq.heappush(l, (cal, i, j))

        suma = 0
        ñ = 0

        while l:
            val, p1, p2 = heapq.heappop(l)

            if self.union(padre, p1, p2):
                suma += val
                ñ += 1

            if ñ == t-1:
                break

        return suma