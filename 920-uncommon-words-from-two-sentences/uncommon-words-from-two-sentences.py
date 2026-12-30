class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: List[str]
        """
        res=[]
        h1={}
        h2={}
        s1=s1.split(" ")
        s2=s2.split(" ")
        for i in range(len(s1)):
            h1[s1[i]]=h1.get(s1[i],0)+1
        for j in range(len(s2)):
            h2[s2[j]]=h2.get(s2[j],0)+1
        for word in h1:
            if h1[word]==1 and word not in s2:
                res.append(word)
        for word in h2:
            if h2[word]==1 and word not in s1:
                res.append(word)
        return res
            
            