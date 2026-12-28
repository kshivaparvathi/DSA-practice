class Solution(object):
    def canThreePartsEqualSum(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        total=sum(arr)
        if len(arr)<3:
            return False
        epart=total//3
        count=0
        j=0
        n=len(arr)
        for i in range(len(arr)):
            count+=arr[i]
            if count==epart:
                j+=1
                count=0
                if j==3:
                    break
        if j==3 and sum(arr[i+1:n])==0:
            return True
        else:
            return False
        