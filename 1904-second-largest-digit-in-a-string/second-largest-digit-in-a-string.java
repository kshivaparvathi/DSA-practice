class Solution {
    public int secondHighest(String s) {
        int flarge=-1;
        int slarge=-1;
        for(int i=0;i<s.length();i++){
            char ch=s.charAt(i);
            if(Character.isDigit(ch)){
                int num=ch-'0';
                if(num>flarge){
                    slarge=flarge;
                    flarge=num;
                }
                else if(num>slarge && num<flarge){
                    slarge=num;
                }
            }
        }
        return slarge;
    }
}