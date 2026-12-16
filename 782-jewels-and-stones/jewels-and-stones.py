class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        je_set=set(jewels)
        count=0
        for stone in stones:
            if stone in je_set:
                count+=1
        del je_set
        return count