class Solution(object):
    def minimumOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i=0
        nums.sort()
        count=0
        while i<len(nums):
            if nums[i]==0:
                i+=1
            else:
                start=nums[i]
                count+=1
                for j in range(i,len(nums)):
                    nums[j]-=start
                i+=1
        return count
