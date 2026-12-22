class Solution {
    public String convertToBase7(int num) {
        String ans="";
        if(num<0){
            ans+='-';
            num=-num;
        }
        if(num==0){
            return "0";
        }
        while(num>0){
            int rem=num%7;
            ans+=String.valueOf(rem);
            num/=7;
        }
        String fina="";
        if(ans.charAt(0)=='-'){
            fina+='-';
            for(int j=ans.length()-1;j>=1;j--){
                fina+=ans.charAt(j);
            }
            return fina;
        }
        else{
            for(int j=ans.length()-1;j>=0;j--){
                fina+=ans.charAt(j);

            }
            return fina;
        }

    }
}