import java.util.*;
class Solution {
    public int heightChecker(int[] heights) {
        int n=heights.length;
        int count=0;
        ArrayList<Integer> l1=new ArrayList<>();
        for(int num : heights){
            l1.add(num);
        }
        Collections.sort(l1);
        for(int i=0;i<heights.length;i++){
            if(heights[i]!=l1.get(i)){
                count+=1;
            }
        }
        return count;
    }
}