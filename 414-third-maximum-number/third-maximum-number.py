class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort(reverse=True)
        first=nums[0]
        j=1
        for i in range(1,len(nums)):
            if nums[i]!=first:
                first=nums[i]
                j+=1
                if j==3:
                    return first
        return nums[0]
        