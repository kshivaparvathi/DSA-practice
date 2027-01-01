class Solution(object):
    def numberOfEmployeesWhoMetTarget(self, hours, target):
        """
        :type hours: List[int]
        :type target: int
        :rtype: int
        """
        n=len(hours)
        hours.sort()
        for i in range(n):
            if hours[i]>=target:
                return n-i
        return 0
