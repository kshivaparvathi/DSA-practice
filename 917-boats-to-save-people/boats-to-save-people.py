class Solution(object):
    def numRescueBoats(self, people, limit):
        """
        :type people: List[int]
        :type limit: int
        :rtype: int
        """
        n=len(people)
        people.sort()
        i=0
        j=n-1
        need=0
        while i<n and j>=i:
            if i==j:
               need+=1
               i+=1
            elif people[i]+people[j]<=limit:
                need+=1
                i+=1
                j-=1
            elif people[i]+people[j]>limit:
                need+=1
                j-=1
        return need
        