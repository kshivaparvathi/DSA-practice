class Solution(object):
    def maximumElementAfterDecrementingAndRearranging(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        arr.sort()
        arr[0]=1
        first=1
        for i in range(1,len(arr)):
            if arr[i]==first+1 or arr[i]==first:
                first=arr[i]
            else:
                arr[i]=first+1
                first=arr[i]
        return max(arr)

