class Solution(object):
    def findComplement(self, num):
        """
        :type num: int
        :rtype: int
        """
        ans=""
        binnum=""
        while num>0:
            rem=num%2
            binnum+=str(rem)
            num//=2
        binnum=binnum[::-1]
        for i in range(len(binnum)):
            if binnum[i]=='0':
                ans+='1'
            else:
                ans+='0'
        final=0
        j=0
        for i in range(len(ans)-1,-1,-1):
            final+=int(ans[i])*2**j
            j+=1
        return final