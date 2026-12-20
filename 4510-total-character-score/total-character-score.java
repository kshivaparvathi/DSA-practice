import java.util.*;
class Solution {
    public int calculateScore(String word, String chars, int[] limits) {
        int score=0;
        HashMap<Character,Integer> map=new HashMap<>();
        for(int k=0;k<word.length();k++){
            char ch=word.charAt(k);
            map.put(ch,map.getOrDefault(ch,0)+1);
        }
        for(int i=0;i<chars.length();i++){
            while(limits[i]>0){
                char ch=chars.charAt(i);
                int freq=map.getOrDefault(ch,0);
                if(freq>0){
                    score+=1;
                    limits[i]-=1;
                    map.put(ch,map.get(ch)-1);
                }
                else{
                    limits[i]=0;
                }
            }
        }
        return score;
    }
}