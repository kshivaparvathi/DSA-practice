class Solution(object):
    def maxScore(self, cardPoints, k):
        """
        :type cardPoints: List[int]
        :type k: int
        :rtype: int
        """
        lsum=0
        rsum=0
        for i in range(k):
            lsum+=cardPoints[i]
        maxsum=lsum
        lind=len(cardPoints)-1
        for j in range(k-1,-1,-1):
            rsum+=cardPoints[lind]
            lind-=1
            lsum-=cardPoints[j]
            maxsum=max(maxsum,lsum+rsum)
        return maxsum