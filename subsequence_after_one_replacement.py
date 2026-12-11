class Solution:
    def canMakeSubsequence(self, s, t):
        a=b=0
        for c in t:
            x=a
            y=b
            if x<len(s) and s[x]==c:
                x+=1
            if y<len(s) and s[y]==c:
                y+=1
            if a<len(s):
                y=max(y,a+1)
            a=x
            b=y
        return b==len(s) or a==len(s)
