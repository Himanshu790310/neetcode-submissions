class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        '''c = 0
        nums.sort()
        while nums:
            if c != nums.pop(0):
                return c
            else:
                c += 1
        return c'''
        c = 0
        for i in range(len(nums)+1):
            if c not in nums:
                return c
            c += 1
            