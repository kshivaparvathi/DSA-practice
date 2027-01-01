class Solution(object):
    def findValidPair(self, s):
        """
        :type s: str
        :rtype: str
        """
        h1={}
        for i in range(len(s)):
            h1[s[i]]=h1.get(s[i],0)+1
        for j in range(len(s)-1):
            a=s[j]
            b=s[j+1]
            if a!=b:
                if h1[a]==int(a) and h1[b]==int(b):
                    return a+b
        return ""
        