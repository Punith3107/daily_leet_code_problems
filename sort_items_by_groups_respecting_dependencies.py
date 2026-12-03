from collections import deque

class Solution:
    def sortItems(self,n,m,group,beforeItems):
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        group_graph=[[] for _ in range(m)]
        item_graph=[[] for _ in range(n)]
        group_indegree=[0]*m
        item_indegree=[0]*n
        for i in range(n):
            for j in beforeItems[i]:
                if group[i]==group[j]:
                    item_graph[j].append(i)
                    item_indegree[i]+=1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]]+=1
        def topo(graph,indegree):
            q=deque(i for i in range(len(indegree)) if indegree[i]==0)
            order=[]
            while q:
                node=q.popleft()
                order.append(node)
                for x in graph[node]:
                    indegree[x]-=1
                    if indegree[x]==0:
                        q.append(x)
            return order if len(order)==len(indegree) else []
        group_order=topo(group_graph,group_indegree)
        item_order=topo(item_graph,item_indegree)
        if not group_order or not item_order:
            return []
        items=[[] for _ in range(m)]
        for i in item_order:
            items[group[i]].append(i)
        ans=[]
        for g in group_order:
            ans.extend(items[g])
        return ans
