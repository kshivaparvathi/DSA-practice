class Solution {
    public boolean isUgly(int n) {
        int[] primef={2,3,5};
        if(n<=0){
            return false;
        }
        for(int i=0;i<3;i++){
            while(n%primef[i]==0){
                n/=primef[i];
            }
        }
        if(n==1){
            return true;
        }
        else{
            return false;
        }
    }
}