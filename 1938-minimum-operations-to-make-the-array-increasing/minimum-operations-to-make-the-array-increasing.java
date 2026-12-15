class Solution {
    public int minOperations(int[] nums) {
        int num=nums[0];
        int ele=0;
        int count=0;
        for(int i=1;i<nums.length;i++){
            if(nums[i]<=num){
                ele=num+1;
                count=count+ele-nums[i];
                nums[i]=ele;
                num=ele;
            }
            else{
                num=nums[i];
            }
        }
        return count;
    }
}