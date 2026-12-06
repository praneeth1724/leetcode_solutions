class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        store = {}
        for i in nums:
            if i in store:
                store[i]=store[i]+1
            else:
                store[i]=1
        for k,v in store.items():
            if v == 1:
                return k
        
