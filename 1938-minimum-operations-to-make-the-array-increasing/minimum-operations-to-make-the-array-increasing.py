class Solution(object):
    def minOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num=nums[0]
        count=0
        for i in range(1,len(nums)):
            if nums[i]<=num:
                count+=num+1-nums[i]
                nums[i]=num+1
                num=num+1
            else:
                num=nums[i]
        return count
        