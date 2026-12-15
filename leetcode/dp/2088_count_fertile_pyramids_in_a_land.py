class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        ans = 0
        for _ in range(2):
            pref = [[0]*m for _ in range(n)]
            for i in range(n):
                curr = 0
                for j in range(m-1, -1, -1):
                    if grid[i][j] == 1:
                        curr+=1
                        pref[i][j] = curr
                    else:
                        curr = 0
                    
            res = [[0]*m for _ in range(n)]
            for i in range(1, n):
                for j in range(m-2):
                    if pref[i-1][j+1] >= 1 and pref[i][j] >= 3:
                        res[i][j] = min(res[i - 1][j + 1] + 1, (pref[i][j] - 1) // 2)
                        ans += res[i][j]
            grid.reverse()

            for row in grid:
                row.reverse()
        return ans