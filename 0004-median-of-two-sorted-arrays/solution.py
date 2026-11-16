class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        nums3 = sorted(nums1 + nums2)
        length = len(nums3)
        if length % 2 != 0:
            return float(nums3[length // 2])
        else:
            m = length // 2
            m2 = (length - 1) // 2
            return (nums3[m] + nums3[m2]) / 2.0

        
            
