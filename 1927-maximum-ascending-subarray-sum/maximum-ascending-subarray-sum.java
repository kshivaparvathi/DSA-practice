class Solution {
    public int maxAscendingSum(int[] nums) {
        int ans=nums[0];
        int currele=nums[0];
        for(int i=1;i<nums.length;i++){
            if(nums[i]<=nums[i-1]){
                currele=nums[i];
            }
            else{
                currele+=nums[i];
            }
            ans=Math.max(ans,currele);
        }
        return ans;
    }
}