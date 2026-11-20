class Solution:
    def isPalindrome(self, x: int) -> bool:
        y=x
        rev=0
        sign = -1 if y < 0 else 1
        x= abs(x)
        while x!=0:
            digit=x%10
            x//=10
            rev = rev*10+digit
        if abs(y) == rev*sign:
            return True
        else:
            return False
