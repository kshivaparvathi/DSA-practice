class Solution(object):
    def simulateArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        n=len(nums)
        while k>0:
            updated=nums[:]
            for i in range(len(updated)):
                if i>0 and nums[i]>nums[i-1]:
                    updated[i]+=1
                if i<n-1 and nums[i]<=nums[i+1]:
                    updated[i]-=1
            nums=updated       
            k-=1
        return updated
        