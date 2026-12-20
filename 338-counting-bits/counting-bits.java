import java.util.*;
class Solution {
    public int[] countBits(int n) {
        ArrayList<Integer> l1=new ArrayList<>();
        for(int i=0;i<=n;i++){
            int count1=0;
            int num=i;
            while(num>0){
                int rem=num%2;
                if(rem==1){
                    count1+=1;
                }
                num/=2;
            }
            l1.add(count1);
        }
        int[] ans=new int[l1.size()];
        for(int i=0;i<l1.size();i++){
            ans[i]=l1.get(i);
        }
        return ans;
    }
}