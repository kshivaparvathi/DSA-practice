class Solution(object):
    def maxAbsoluteSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxcur=0
        mincur=0
        maxsum=0
        minsum=0
        for i in range(len(nums)):
            maxcur=max(nums[i],maxcur+nums[i])
            mincur=min(nums[i],mincur+nums[i])

            minsum=min(minsum,mincur)
            maxsum=max(maxsum,maxcur)
        return max(maxsum,abs(minsum))

        