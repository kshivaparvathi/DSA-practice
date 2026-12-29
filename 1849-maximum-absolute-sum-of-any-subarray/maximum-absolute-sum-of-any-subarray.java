class Solution {
    public int maxAbsoluteSum(int[] nums) {
        int maxsum=0;
        int minsum=0;
        int mincur=0;
        int maxcur=0;
        for(int i=0;i<nums.length;i++){
            maxcur=Math.max(nums[i],nums[i]+maxcur);
            mincur=Math.min(nums[i],nums[i]+mincur);
            maxsum=Math.max(maxsum,maxcur);
            minsum=Math.min(minsum,mincur);

        } 
        return Math.max(maxsum,Math.abs(minsum));
    }
}