import java.util.*;
class Solution {
    public String kthDistinct(String[] arr, int k) {
        HashMap<String,Integer> map=new HashMap<>();
        for(int i=0;i<arr.length;i++){
            String ch=arr[i];
            map.put(ch,map.getOrDefault(ch,0)+1);
        }
        int l=0;
        for(int j=0;j<arr.length;j++){
            int freq=map.get(arr[j]);
            if(freq==1){
                l++;
                if(l==k){
                    return arr[j];
                }
            }
        }
        return "";
    }
}