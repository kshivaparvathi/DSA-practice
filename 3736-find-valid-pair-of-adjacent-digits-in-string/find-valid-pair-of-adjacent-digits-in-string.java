import java.util.*;
class Solution {
    public String findValidPair(String s) {
        HashMap<Character,Integer> map=new HashMap<>();
        for(int i=0;i<s.length();i++){
            char ch=s.charAt(i);
            map.put(ch,map.getOrDefault(ch,0)+1);
        }
        for(int j=0;j<s.length()-1;j++){
            char a=s.charAt(j);
            char b=s.charAt(j+1);
            if(a!=b){
                if(map.get(a)==a-'0' && map.get(b)==b-'0'){
                    return a+""+b;
                }
            }
        }
        return "";
    }
}