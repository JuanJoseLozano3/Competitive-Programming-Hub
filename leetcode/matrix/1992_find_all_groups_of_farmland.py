class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        check = []
        for i in range(len(land)):
            c = [False]*len(land[0])
            check.append(c)
        
        resp = []
        for i in range(len(land)):
            for j in range(len(land[0])):
                if(check[i][j]==True):
                    continue
                if(land[i][j] == 1):
                    for k in range(i,len(land)):
                        if(land[k][j]==0):
                            k-=1
                            break
                        for l in range(j,len(land[0])):
                            if(land[k][l]==0):
                                l-=1
                                break
                            check[k][l]=True
                    resp.append([i,j,k,l])
        
        return resp
