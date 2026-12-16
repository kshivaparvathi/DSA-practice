class Solution {
    public int jump(int[] nums) {
        int farthest=0;
        int currend=0;
        int jump=0;
        int n=nums.length;
        for(int i=0;i<n-1;i++){
            if(nums[i]+i>farthest){
                farthest=nums[i]+i;
            }
            if(i==currend){
                jump+=1;
                currend=farthest;
                if(currend>n){
                    break;
                }
            }

        }
        return jump;
    }

}