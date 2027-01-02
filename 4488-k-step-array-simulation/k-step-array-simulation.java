import java.util.*;
class Solution {
    public int[] simulateArray(int[] nums, int k) {
        //int[] updated=Arrays.copyOf(nums,nums.length);
        int n=nums.length;
        while(k>0){
            int[] updated=nums.clone();
            for(int i=0;i<nums.length;i++){
                if(i>0 && nums[i]>nums[i-1]){
                    updated[i]+=1;
                }
                if(i<n-1 && nums[i]<=nums[i+1]){
                    updated[i]-=1;
                }
            }
            nums=updated;
            k-=1;  
        }
        return nums;
    }
}