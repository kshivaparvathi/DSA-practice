class Solution(object):
    def detectCapitalUse(self, word):
        """
        :type word: str
        :rtype: bool
        """
        uppercount=0
        lowercase=0
        for ch in word:
            if ch.isupper():
                uppercount+=1
            else:
                lowercase+=1
        if uppercount==1 and word[0].isupper():
            return True
        elif lowercase==len(word):
            return True
        elif uppercount==len(word):
            return True
        else:
            return False
            
        