import java.util.*;
class Solution {
    public int thirdMax(int[] nums) {
        Arrays.sort(nums);
        int first=nums[nums.length-1];
        int j=1;
        for(int i=nums.length-2;i>=0;i--){
            if(nums[i]!=first){
                first=nums[i];
                j+=1;
                if(j==3){
                    return first;
                }
            }
        }
        return nums[nums.length-1];
    }
}