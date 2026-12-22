class Solution:
    def minDeletion(self,s,k):
        freq={}
        for c in s:
            freq[c]=freq.get(c,0)+1
        return sum(sorted(freq.values())[:len(freq)-k]) if len(freq)>k else 0
