class Solution(object):
    def checkPerfectNumber(self, num):
        """
        :type num: int
        :rtype: bool
        """
        ans=1
        i=2
        if num==1:
            return False
        while i*i<=num:
            if num%i==0:
                ans+=i
                if i!=num//i:
                    ans+=num//i
            i+=1
        return True if ans==num else False