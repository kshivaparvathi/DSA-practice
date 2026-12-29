class Solution(object):
    def maxAscendingSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans=nums[0]
        currele=nums[0]
        for i in range(1,len(nums)):
            if nums[i]<=nums[i-1]:
                currele=nums[i]
            else:
                currele+=nums[i]
            ans=max(ans,currele)
        return ans
            



        