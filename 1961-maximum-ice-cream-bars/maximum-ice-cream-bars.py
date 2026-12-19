class Solution(object):
    def maxIceCream(self, costs, coins):
        """
        :type costs: List[int]
        :type coins: int
        :rtype: int
        """
        costs.sort()
        need=0
        for i in range(len(costs)):
            if coins>=costs[i]:
                need+=1
                coins-=costs[i]
                if coins<=0:
                    return need
        return need   
            

        