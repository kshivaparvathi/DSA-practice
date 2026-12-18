class Solution(object):
    def lastStoneWeight(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        stones.sort(reverse=True)
        while len(stones)>1:
            x=stones[1]
            y=stones[0]
            if x==y:
                stones=sorted(stones[2:],reverse=True)
            elif x!=y:
                stones[0]=y-x
                stones=sorted(stones[:1]+stones[2:],reverse=True)
        return stones[0] if len(stones)==1 else 0
