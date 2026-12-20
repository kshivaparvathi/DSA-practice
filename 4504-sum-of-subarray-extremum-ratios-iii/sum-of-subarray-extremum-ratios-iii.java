class Solution {
    public long extremumRatioSum(int[] nums) {
        long score=0;
        long count=1;
        for(int i=1;i<nums.length;i++){
            if(nums[i]==nums[i-1]){
                count+=1;
            }
            else{
                score+=(long)(count*(count+1)/2);
                count=1;
            }
            
        }
        score+=(long)(count*(count+1)/2);
        return score;
    }
}