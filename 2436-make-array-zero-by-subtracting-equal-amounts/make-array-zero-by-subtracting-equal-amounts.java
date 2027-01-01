import java.util.*;
class Solution {
    public int minimumOperations(int[] nums) {
        Arrays.sort(nums);
        int count=0;
        for(int i=0;i<nums.length;i++){
            if(i==0 && nums[i]!=0){
                count+=1;
            }
            else if(i>0 && nums[i]!=nums[i-1]){
                count+=1;
            }
        }
        return count;
        
    }
}