class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        t = len(hamsters)
        if(t==1 and hamsters[0]=="H"):
            return -1
        if(t==1 and hamsters[0]=="."):
            return 0
        if(hamsters[0]== "H" and hamsters[1]!="."):
            return -1
        if(hamsters[-1]== "H" and hamsters[-2]!="."):
            return -1
        
        c = 0
        stack = []

        if(hamsters[0]=="H"):
            stack.append(0)

        for i in range(1,t-1):
            if(hamsters[i-1]== "H" and hamsters[i]=="H" and hamsters[i+1]=="H"):
                return -1
            if(hamsters[i]=="H"):
                stack.append(i)
        
        if(t>1 and hamsters[-1]=="H"):
            stack.append(t-1)

        stack = stack[::-1]
        i = len(stack)-1
        while len(stack)>1:
            if(abs(stack[i]-stack[i-1]) == 2):
                c+=1
                stack.pop()
                stack.pop()
                i-=2
            else:
                c+=1
                stack.pop()
                i-=1
        if(len(stack)==1):
            c+=1
        return c



            
            
        
