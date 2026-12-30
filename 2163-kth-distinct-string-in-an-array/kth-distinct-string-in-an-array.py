class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        h1={}
        for i in range(len(arr)):
            h1[arr[i]]=h1.get(arr[i],0)+1
        l=0
        for j in range(len(arr)):
            if h1[arr[j]]==1:
                l+=1
                if l==k:
                    return arr[j]
        return ""       
        