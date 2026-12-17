class Solution(object):
    def totalMoney(self, n):
        """
        :type n: int
        :rtype: int
        """
        cursum=0
        prevm=1
        prev=0
        j=0
        for i in range(1,n+1):
            if j==7:
                cursum+=prevm+1
                prevm=prevm+1
                prev=prevm
                j=1
            else:
                cursum+=prev+1
                prev=prev+1
                j+=1  
        return cursum
           
        