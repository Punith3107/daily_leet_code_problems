class Solution:
    def smallestStringWithSwaps(self,s,pairs):
        n=len(s)
        parent=list(range(n))

        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]

        def union(a,b):
            x=find(a)
            y=find(b)
            if x!=y:
                parent[x]=y

        for a,b in pairs:
            union(a,b)

        groups={}
        for i in range(n):
            root=find(i)
            groups.setdefault(root,[]).append(i)

        ans=list(s)
        for indices in groups.values():
            chars=sorted(s[i] for i in indices)
            for i,ch in zip(sorted(indices),chars):
                ans[i]=ch

        return ''.join(ans)
