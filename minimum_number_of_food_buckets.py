class Solution:
    def minimumBuckets(self, hamsters):
        s=list(hamsters)
        count=0
        for i in range(len(s)):
            if s[i]=='H':
                if i>0 and s[i-1]=='B':
                    continue
                if i+1<len(s) and s[i+1]=='.':
                    s[i+1]='B'
                elif i>0 and s[i-1]=='.':
                    s[i-1]='B'
                else:
                    return -1
                count+=1
        return count
