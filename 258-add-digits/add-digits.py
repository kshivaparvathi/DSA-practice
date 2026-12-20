class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        while (len(str(num)))>1:
            csum=0;
            while(num>0):
                rem=num%10
                csum+=rem
                num/=10
            num=csum
        return num
        