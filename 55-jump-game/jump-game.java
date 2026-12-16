class Solution {
    public boolean canJump(int[] nums) {
        int first=nums[0];
        int n=nums.length;
        for(int i=1;i<=nums.length-1;i++){
            first-=1;
            if(first<0){
                return false;
            }
            if(nums[i]>first){
                first=nums[i];
            }
            if(first<=0 && i!=n-1){
                return false;
            }
        }
        return true;

    }
}