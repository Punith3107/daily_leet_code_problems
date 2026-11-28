class Solution:
    def maximumSaleItems(self, items, budget):
        n=len(items)
        mn=min(p for f,p in items)
        mx=max(f for f,p in items)
        freq=[0]*(mx+1)

        for f,p in items:
            freq[f]+=1

        for i in range(1,mx+1):
            for j in range(i*2,mx+1,i):
                freq[i]+=freq[j]

        items.sort(key=lambda x:x[1])
        ans=0

        for f,p in items:
            if p>2*mn:
                break
            cnt=freq[f]-1
            take=min(cnt,budget//p)
            ans+=take*2
            budget-=take*p

        return ans+budget//mn
