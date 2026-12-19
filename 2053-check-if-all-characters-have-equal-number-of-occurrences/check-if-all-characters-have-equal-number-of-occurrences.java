import java.util.*;
class Solution {
    public boolean areOccurrencesEqual(String s) {
        HashMap<Character,Integer> h1=new HashMap<>();
        char ch;
        for(int i=0;i<s.length();i++){
            ch=s.charAt(i);
            h1.put(ch,h1.getOrDefault(ch,0)+1);
        }
        int first=h1.get(s.charAt(0));
        for(int freq : h1.values()){
            if(first!=freq){
                return false;
            }
        }
        return true;
    }
}