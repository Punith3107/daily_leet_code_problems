class Solution:
    def appealSum(self,s):
        last=[-1]*26
        ans=0
        total=0

        for i,c in enumerate(s):
            x=ord(c)-ord('a')
            total+=i-last[x]
            last[x]=i
            ans+=total

        return ans
