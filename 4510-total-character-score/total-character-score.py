class Solution(object):
    def calculateScore(self, word, chars, limits):
        """
        :type word: str
        :type chars: str
        :type limits: List[int]
        :rtype: int
        """
        h1={}
        for i in range(len(word)):
            h1[word[i]]=h1.get(word[i],0)+1
        score=0
        for i in range(len(chars)):
            while limits[i]>0:
                freq=h1.get(chars[i],0)
                if freq>0:
                    score+=1
                    h1[chars[i]]-=1
                    limits[i]-=1
                else:
                    score+=0
                    limits[i]=0
        return score
