class Solution(object):
    def countWords(self, words1, words2):
        """
        :type words1: List[str]
        :type words2: List[str]
        :rtype: int
        """
        h1_word1={}
        h2_word2={}
        for i in range(len(words1)):
            h1_word1[words1[i]]=h1_word1.get(words1[i],0)+1
        for j in range(len(words2)):
            h2_word2[words2[j]]=h2_word2.get(words2[j],0)+1
        count=0
        for i in range(len(words1)):
            if h1_word1.get(words1[i],0)==1 and h2_word2.get(words1[i],0)==1:
                count+=1
        return count