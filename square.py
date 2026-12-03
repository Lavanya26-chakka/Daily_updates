class Solution(object):
    def mySqrt(self, x):
        i=0
        while (i+1)*(i+1)<=x:
            i=i+1
        return i    

obj1=Solution()
r1=obj1.mySqrt(5)
print(r1)        
        