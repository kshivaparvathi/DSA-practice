import java.util.*;
class Solution {
    public long findPermutationDifference(String s, String t) {
        HashMap<Character,ArrayList<Integer>> m1=new HashMap<>();
        HashMap<Character,ArrayList<Integer>> m2=new HashMap<>();
        for(int i=0;i<s.length();i++){
            if(!m1.containsKey(s.charAt(i))){
                m1.put(s.charAt(i),new ArrayList<>());
            }
            m1.get(s.charAt(i)).add(i);
        }
        for(int j=0;j<t.length();j++){
            if(!m2.containsKey(t.charAt(j))){
                m2.put(t.charAt(j),new ArrayList<>());
            }
            m2.get(t.charAt(j)).add(j);
        }
        long psum=0;
        for(char ch : m1.keySet()){
            for(int i=0;i<m1.get(ch).size();i++){
                psum+=Math.abs(m1.get(ch).get(i)-m2.get(ch).get(i));
            }
        }
        return psum;

    }
}