class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        h1={}
        for i in range(len(s)):
            h1[s[i]]=h1.get(s[i],0)+1
        h1_sorted=sorted(h1.values())
        i=0
        count=0
        n=len(h1_sorted)
        while n>k:
            freq=h1_sorted[i]
            i+=1
            count+=freq
            n-=1
        return count

