class Solution:
    def reverseString(self, s: list[str]) -> None:
        n = len(s)-1
        for i in range(len(s)):
            if n>i:
                s[i],s[n]=s[n],s[i]
            n-=1
