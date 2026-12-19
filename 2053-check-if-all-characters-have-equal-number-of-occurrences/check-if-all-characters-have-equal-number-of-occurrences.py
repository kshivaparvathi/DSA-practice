class Solution(object):
    def areOccurrencesEqual(self, s):
        """
        :type s: str
        :rtype: bool
        """
        h1={}
        for i in range(len(s)):
            h1[s[i]]=h1.get(s[i],0)+1
        first=list(h1.values())[0]
        for i in h1.values():
            if i!=first:
                return False      
        return True