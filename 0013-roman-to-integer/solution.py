class Solution:
    def romanToInt(self, s: str) -> int:
        symbols = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        nums = list(map(symbols.get,s))
        
        total = 0
        for i in range(len(nums)):
            if i+1 < len(nums) and nums[i] < nums[i+1]:
                    total = total - nums[i]
            else:
                    total = total + nums[i]
        return total        

