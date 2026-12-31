class Solution {
    public int maxLevel(int x, int fastRate, int slowRate, int t) {
        while(t>0){
            if(x==100){
                break;
            }
            if(x<70){
                if(t>=fastRate){
                    x+=1;
                    t-=fastRate;
                }
                else{
                    return x;
                }
            }
            else if(x>=70){
                if(t>=slowRate){
                    x+=1;
                    t-=slowRate;
                }
                else{
                    return x;
                }
            }
        }
        return x;
    }
}