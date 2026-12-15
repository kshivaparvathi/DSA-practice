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
                ele=num+1
                count+=ele-nums[i]
                nums[i]=ele
                num=ele
            else:
                num=nums[i]
        return count
        