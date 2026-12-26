class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        lights=[False]*101
        for b in bulbs:
            lights[b]=not lights[b]
        res=[]
        for i in range(1,101):
            if lights[i]:
                res.append(i)
        return res
        