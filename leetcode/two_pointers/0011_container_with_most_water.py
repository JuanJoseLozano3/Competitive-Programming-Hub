class Solution:
    def maxArea(self, height: list[int]) -> int:
        ini = 0
        fin = len(height)-1
        g = 0
        while ini < fin:
            tam = min(height[ini],height[fin])
            #print(tam*(fin-ini), ini,fin)
            g = max(g, tam*(fin-ini))
            if(height[ini]<height[fin]):
                ini += 1
            else:
                fin -= 1
        return g