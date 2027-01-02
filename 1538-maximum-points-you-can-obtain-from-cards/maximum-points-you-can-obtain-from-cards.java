class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int score=0;
        int rsum=0,lsum=0;
        for(int i=0;i<k;i++){
            lsum+=cardPoints[i];
        }
        int maxsum=lsum;
        int lasti=cardPoints.length-1;
        for(int j=k-1;j>=0;j--){
            lsum-=cardPoints[j];
            rsum+=cardPoints[lasti];
            lasti--;
            if(lsum+rsum>maxsum){
                maxsum=lsum+rsum;
            }
        }
        return maxsum;
    }
}