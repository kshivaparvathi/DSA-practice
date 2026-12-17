class Solution {
    public int totalMoney(int n) {
        int prevm=1;
        int currm=0;
        int prev=0;
        int j=0;
        for(int i=1;i<=n;i++){
            if(j==7){
                currm+=prevm+1;
                prevm=prevm+1;
                prev=prevm;
                j=1;
            }
            else{
                currm+=prev+1;
                prev=prev+1;
                j+=1;
            }

        }
        return currm;

    }
}