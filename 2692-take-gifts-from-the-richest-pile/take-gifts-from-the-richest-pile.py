import math
class Solution(object):
    def pickGifts(self, gifts, k):
        """
        :type gifts: List[int]
        :type k: int
        :rtype: int
        """
        gifts.sort(reverse=True)
        while k>0:
            maxg=max(gifts)
            ind=gifts.index(maxg)
            gifts[ind]=int(math.sqrt(maxg))
            k-=1
        return sum(gifts)