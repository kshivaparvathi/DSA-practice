class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        while t>0:
            if x==100:
                break
            if x<70:
                if t>=fastRate:
                    x+=1
                    t-=fastRate
                else:
                    return x
            elif x>=70:
                if t>=slowRate:
                    x+=1
                    t-=slowRate
                else:
                    return x    
        return x