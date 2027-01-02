class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        large=-1
        flarge=-1
        for i in range(len(s)):
            if s[i].isdigit():
                if int(s[i])>large and int(s[i])>flarge:
                    large=flarge
                    flarge=int(s[i])
                elif int(s[i])<flarge and int(s[i])>large:
                    large=int(s[i])
        return large

        