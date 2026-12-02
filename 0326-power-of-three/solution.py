class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n == 1:
            return True
        else:
            while n > 4:
                n/=3
            if n == 3:
                return True
            else:
                return False
        
