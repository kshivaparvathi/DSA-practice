class Solution(object):
    def balancedStringSplit(self, s):
        """
        :type s: str
        :rtype: int
        """
        rcount=0
        lcount=0
        count=0
        for i in range(len(s)):
            if s[i]=='R':
                rcount+=1
            else:
                lcount+=1
            if rcount==lcount:
                count+=1
                rcount=0
                lcount=0
        return count

        