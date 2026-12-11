class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        duplicates = []
        for i in nums:
            if i in seen:
                duplicates.append(i)
            else:
                seen.add(i)
        if duplicates:
            return True
        else:
            return False
