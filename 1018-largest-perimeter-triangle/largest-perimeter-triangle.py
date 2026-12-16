class Solution(object):
    def largestPerimeter(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        n=len(nums)
        maxp=0
        for i in range(0,n-3+1,1):
            peri=sum(nums[i:i+2])
            if peri>nums[i+2]:
                maxp=max(maxp,peri+nums[i+2])
        return maxp