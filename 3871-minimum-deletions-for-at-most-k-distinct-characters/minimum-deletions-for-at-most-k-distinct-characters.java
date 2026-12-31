import java.util.*;
class Solution {
    public int minDeletion(String s, int k) {
        HashMap<Character,Integer> map=new HashMap<>();
        for(int i=0;i<s.length();i++){
            map.put(s.charAt(i),map.getOrDefault(s.charAt(i),0)+1);
        }
        ArrayList<Integer> l1=new ArrayList<>(map.values());
        Collections.sort(l1);
        int n=l1.size();
        int i=0;
        int count=0;
        while(n>k){
            count+=l1.get(i);
            i+=1;
            n-=1;
        }
        return count;
    }
}