import java.util.*;
class Solution {
    public List<Integer> minSubsequence(int[] nums) {
        ArrayList<Integer> ans=new ArrayList<>();
        Arrays.sort(nums);
        int csum=0;
        for(int i=nums.length-1;i>=0;i--){
            csum+=nums[i];
        }
        int nsum=0;
        for(int i=nums.length-1;i>=0;i--){
            nsum+=nums[i];
            csum-=nums[i];
            if(nsum>csum){
                ans.add(nums[i]);
                return ans;
            }
            else{
                ans.add(nums[i]);
            }
            
        }
        return ans;
    }
}