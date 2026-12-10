class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
        if x == 3 or x == 2:
            return 1
        if x == 5:
            return 2
        for i in range(0,int(x/2)+1):
            if i*i == x:
                return i
            else:
                if i*i > x:
                    return i-1
