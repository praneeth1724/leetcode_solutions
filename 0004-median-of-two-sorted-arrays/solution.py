class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        nums3 = nums1+nums2
        nums3.sort()
        length=len(nums3)
        if length%2 != 0:
            m = (length)//2
            return nums3[m]
        else:
             m= (length)//2
             m2= (length-1)//2
             f=((nums3[m]+nums3[m2])/2)
             return f
    
