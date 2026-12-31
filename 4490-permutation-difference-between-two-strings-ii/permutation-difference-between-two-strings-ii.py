class Solution(object):
    def findPermutationDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        h1={}
        h2={}
        for i in range(len(s)):
            if s[i] not in h1:
                h1[s[i]]=[]
            h1[s[i]].append(i)
        for j in range(len(t)):
            if t[j] not in h2:
                h2[t[j]]=[]
            h2[t[j]].append(j)
        psum=0
        for ch in h1:
            for i in range(len(h1[ch])):
                psum+=abs(h1[ch][i]-h2[ch][i])
        return psum

            
        
        