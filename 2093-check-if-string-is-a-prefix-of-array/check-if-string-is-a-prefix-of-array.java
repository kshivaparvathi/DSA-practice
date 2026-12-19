class Solution {
    public boolean isPrefixString(String s, String[] words) {
        int n=s.length();
        int m=words.length;
        int i=0;
        int j=0;
        while(i<n && j<m){
            String st=words[j];
            int p=0;
            while(p<st.length() && i<n){
                if(s.charAt(i)==st.charAt(p)){
                    i+=1;
                    p+=1;
                }
                else{
                    return false;
                }
                if(i>=n && p<st.length()){
                    return false;
                }
            }
            j+=1;
            if(j>=m && i<n){
                return false;
            }
        }
        return true;
    }
}