class Solution {
    public List<String> summaryRanges(int[] nums) {
        ArrayList<String> l1=new ArrayList<>();
        if(nums.length==0){
            return l1;
        }
        int start=nums[0];
        int end=nums[0];
        for(int i=1;i<nums.length;i++){
            if(nums[i]==end+1){
                end=nums[i];
            }
            else{
                if(start==end){
                    l1.add(String.valueOf(start));
                    start=nums[i];
                    end=nums[i];
                }
                else{
                l1.add(start+"->"+end);
                start=nums[i];
                end=nums[i];
            }
            }
        }
        if(start==end){
            l1.add(String.valueOf(start));
        }
        else{
        l1.add(start+"->"+end);
        }
        return l1;
    }
}