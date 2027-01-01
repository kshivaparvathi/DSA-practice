class Solution(object):
    def minimumOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        count=0
        n=len(nums)
        for i in range(len(nums)):
            if nums[i]==0:
                continue
            elif i<n and nums[i]!=nums[i-1]:
                count+=1
            elif i==0 and nums[i]!=0:
                count+=1
        return count
        