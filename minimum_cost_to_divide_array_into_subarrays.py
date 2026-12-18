class Solution:
    def minimumCost(self,nums,cost,k):
        n=len(nums)
        p=[0]*(n+1)
        c=[0]*(n+1)

        for i in range(n):
            p[i+1]=p[i]+nums[i]
            c[i+1]=c[i]+cost[i]

        inf=float('inf')
        prev=[inf]*(n+1)
        prev[0]=0
        ans=inf

        for cnt in range(1,n+1):
            cur=[inf]*(n+1)
            hull=[]
            head=0

            for r in range(cnt,n+1):
                s=r-1

                if prev[s]!=inf:
                    m=-c[s]
                    b=prev[s]

                    while len(hull)-head>=2:
                        m1,b1=hull[-2]
                        m2,b2=hull[-1]

                        if (b2-b1)*(m2-m)>=(b-b2)*(m1-m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m,b))

                x=p[r]+k*cnt

                while head+1<len(hull) and hull[head][0]*x+hull[head][1]>=hull[head+1][0]*x+hull[head+1][1]:
                    head+=1

                m,b=hull[head]
                cur[r]=x*c[r]+m*x+b

            ans=min(ans,cur[n])
            prev=cur

        return ans
