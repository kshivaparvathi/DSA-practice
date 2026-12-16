import java.util.*;
class Solution {
    public int numRescueBoats(int[] people, int limit) {
        Arrays.sort(people);
        int boat=0;
        int i=0;
        int j=people.length-1;
        int n=people.length;
        while(i<n && j>=i)
        {
            if(i==j){
                boat+=1;
                j-=1;
            }
            else{
            if(people[i]+people[j]<=limit){
                boat+=1;
                i+=1;
                j-=1;
            }
            else{
                boat+=1;
                j-=1;
            }
        }
        }
        return boat;
    }
}