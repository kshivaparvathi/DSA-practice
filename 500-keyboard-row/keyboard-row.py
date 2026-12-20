class Solution(object):
    def findWords(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        firstrow="qwertyuiop"
        secondrow="asdfghjkl"
        thirdrow="zxcvbnm"
        ans=[]
        for i in range(len(words)):
            st=words[i]
            j=0
            count=1
            if st[j].lower() in firstrow:
                for k in range(1,len(st)):
                    if st[k].lower() not in firstrow:
                        break
                    else:
                        count+=1
                if count==len(st):
                    ans.append(st)
            elif st[j].lower() in secondrow:
                for k in range(1,len(st)):
                    if st[k].lower() not in secondrow:
                        break
                    else:
                        count+=1
                if count==len(st):
                    ans.append(st)
            else:
                for k in range(1,len(st)):
                    if st[k].lower() not in thirdrow:
                        break
                    else:
                        count+=1
                if count==len(st):
                    ans.append(st)
        return ans
        