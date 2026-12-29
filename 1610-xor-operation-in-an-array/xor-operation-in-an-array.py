class Solution(object):
    def xorOperation(self, n, start):
        """
        :type n: int
        :type start: int
        :rtype: int
        """
        nums=[]
        for i in range(n):
            ele=start+(2*i)
            nums.append(ele)
        xor=0
        for i in range(len(nums)):
            xor^=nums[i]
        return xor

        