class Solution(object):
    def minSubsequence(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums.sort(reverse=True)
        ssum=0
        ssum=nums[0]
        for i in range(1,len(nums)):
            if ssum>sum(nums[i:]):
                return nums[:i]
            else:
                ssum+=nums[i]
        
        return nums