import java.util.*;
class Solution {
    public int largestPerimeter(int[] nums) {
        Arrays.sort(nums);
        int n=nums.length;
        int maxp=0;
        for(int i=0;i<=n-3;i++){
           int peri=nums[i]+nums[i+1];
           if(peri>nums[i+2] && peri+nums[i+2]>maxp){
            maxp=peri+nums[i+2];
           }
        }
        return maxp;
    }
}