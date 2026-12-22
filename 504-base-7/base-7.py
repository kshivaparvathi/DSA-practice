class Solution(object):
    def convertToBase7(self, num):
        """
        :type num: int
        :rtype: str
        """
        bas7=""
        if num==0:
            return "0"
        if num<0:
            bas7+='-'
            num=-num
        while num>0:
            rem=num%7
            bas7+=str(rem)
            num//=7
        if bas7[0]=='-':
            return bas7[0]+bas7[:0:-1]
        else:
            return bas7[::-1]
        
        