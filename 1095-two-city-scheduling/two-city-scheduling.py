class Solution(object):
    def twoCitySchedCost(self, costs):
        """
        :type costs: List[List[int]]
        :rtype: int
        """
        costs.sort(key=lambda x:x[0]-x[1])
        ans=0
        n=len(costs)
        for i in range(len(costs)):
            if i<n//2:
                ans+=costs[i][0]
            else:
                ans+=costs[i][1]
        return ans

            


        