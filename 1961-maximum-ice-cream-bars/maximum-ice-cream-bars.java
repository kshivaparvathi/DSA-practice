import java.util.*;
class Solution {
    public int maxIceCream(int[] costs, int coins) {
        int buy=0;
        Arrays.sort(costs);
        for(int i=0;i<costs.length;i++){
            if(costs[i]<=coins){
                buy+=1;
                coins-=costs[i];
                if(coins<=0){
                    return buy;
                }
            }

        }
        return buy;      
    }
}