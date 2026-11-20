class Solution:
    def reverse(self, x: int) -> int:
             INT_MAX = 2**31-1
             INT_min = -2**31
             rev=0
             sign = -1 if x<0 else 1
             x=abs(x)
             while x!=0:
                digit=(abs(x))%10
                x//=10
                
                if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                      return 0
                if sign == -1 and rev == INT_MAX // 10 and digit > 8:
                      return 0
                rev=rev*10+digit
             return sign*rev
