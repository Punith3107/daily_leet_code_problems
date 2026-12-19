class Solution:
    def isPrefixString(self,s,words):
        t=""
        for w in words:
            t+=w
            if t==s:
                return True
            if len(t)>len(s):
                return False
        return False
