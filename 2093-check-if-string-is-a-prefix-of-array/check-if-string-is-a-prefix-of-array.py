class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        i=0
        n=len(s)
        j=0
        while i<n and j<len(words):
            st=words[j]
            p=0
            while i<n and p<len(st):
                if s[i]==st[p]:
                    i+=1
                    p+=1
                else:
                    return False
            if i>=n and p<len(st):
                return False
            j+=1
            if i<n and j>=len(words):
                return False
        return True
            