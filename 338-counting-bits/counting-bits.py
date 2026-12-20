class Solution(object):
    def countBits(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        ans=[]
        for i in range(n+1):
            num=i
            count1=0
            while num>0:
                rem=num%2
                if rem==1:
                    count1+=1
                num//=2
            ans.append(count1)
        return ans


           