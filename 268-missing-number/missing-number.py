class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        expsum = n*(n+1)//2
        actsum = 0

        for i in range(0,n):
            actsum += nums[i]
        missingNumber = expsum - actsum

        return missingNumber 