class Solution {
    public int addDigits(int num) {
        while(String.valueOf(num).length()>1){
            int csum=0;
            while(num>0){
                int rem=num%10;
                csum+=rem;
                num/=10;
            }
            num=csum;
        }
        return num;
    }
}