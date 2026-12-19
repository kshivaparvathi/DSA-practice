class Solution(object):
    def summaryRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: List[str]
        """
        ans=[]
        if not nums:
            return []
        start=nums[0]
        end=start
        for i in range(1,len(nums)):
            if nums[i]==end+1:
                end=nums[i]
            else:
                if end==start:
                    ans.append(str(start))
                    start=nums[i]
                    end=nums[i]
                else:
                    ans.append(str(start)+"->"+str(end))
                    start=nums[i]
                    end=nums[i]
        if end==start:
            ans.append(str(start))
        else:
            ans.append(str(start)+"->"+str(end))
        return ans



        