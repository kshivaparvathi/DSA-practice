import java.util.Arrays;
class Solution {
    public int maximumElementAfterDecrementingAndRearranging(int[] arr) {
        int n=arr.length;
        Arrays.sort(arr);
        int first=1;
        arr[0]=1;
        for(int i=1;i<arr.length;i++){
            if(arr[i]==first || arr[i]==first+1){
                first=arr[i];
            }
            else{
                arr[i]=first+1;
                first=arr[i];
            }
        }
        return first;
        
    }
}