class Solution {
    public long pickGifts(int[] gifts, int k) {
        while(k>0){
            int maxn=0;
            int ind=0;
            for(int i=0;i<gifts.length;i++){
                if(gifts[i]>maxn){
                    maxn=gifts[i];
                    ind=i;
                }
            }
            k-=1;
            gifts[ind]=(int)Math.sqrt(maxn);
        }
        long csum=0;
        for(int i=0;i<gifts.length;i++){
            csum+=gifts[i];
        }
        return csum;
    }
}