class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent=list(range(n))
        size=[1]*n

        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]

        ans=[]

        for u,v in requests:
            a=find(u)
            b=find(v)

            if a==b:
                ans.append(True)
                continue

            valid=True
            for x,y in restrictions:
                p=find(x)
                q=find(y)
                if (p==a and q==b) or (p==b and q==a):
                    valid=False
                    break

            if valid:
                if size[a]<size[b]:
                    a,b=b,a
                parent[b]=a
                size[a]+=size[b]

            ans.append(valid)

        return ans
