class Solution {
    public int maxProfit(int[] prices) {
        int profit=0;
        int n=prices.length;
        int mini=prices[0];
        for(int i=1;i<=n-1;i++){
            if(prices[i]-mini>profit){
                profit=prices[i]-mini;
            }
            if(prices[i]<mini){
                mini=prices[i];
            }
        }
        return profit;
    }
}