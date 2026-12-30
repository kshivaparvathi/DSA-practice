import java.util.*;
class Solution {
    public String[] uncommonFromSentences(String s1, String s2) {
        String[] word1=s1.trim().split("\\s+");
        String[] word2=s2.trim().split("\\s+");
        HashMap<String,Integer> m1=new HashMap<>();
        HashMap<String,Integer> m2=new HashMap<>();
        for(int i=0;i<word1.length;i++){
            m1.put(word1[i],m1.getOrDefault(word1[i],0)+1);
        }
        for(int j=0;j<word2.length;j++){
            m2.put(word2[j],m2.getOrDefault(word2[j],0)+1);
        }
       ArrayList<String> ans=new ArrayList<>();
        for(String word : word1){
            if(m1.get(word)==1 && m2.getOrDefault(word,0)==0){
                ans.add(word);
            }
        }
        for(String word : word2){
            if(m2.get(word)==1 && m1.getOrDefault(word,0)==0){
                ans.add(word);
            }
        }
        return ans.toArray(new String[0]);
    }
}