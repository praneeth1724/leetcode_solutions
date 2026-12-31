class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count=0
        count1=0
        for i in nums:
            if i==0:
                if count > count1:
                    count1=count
                count=0
            else:
                count+=1
        return max(count,count1)