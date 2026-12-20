class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        score=0
        count=1
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                count+=1
            else:
                score+=(count*(count+1)//2)
                count=1
        score+=(count*(count+1)//2)
        return score

           