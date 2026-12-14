class Solution:
    def countPyramids(self, grid):
        m=len(grid)
        n=len(grid[0])
        def count(a):
            dp=[[0]*n for _ in range(m)]
            ans=0
            for i in range(m):
                for j in range(n):
                    if a[i][j]:
                        if i==0 or j==0 or j==n-1:
                            dp[i][j]=1
                        else:
                            dp[i][j]=1+min(dp[i-1][j-1],dp[i-1][j],dp[i-1][j+1])
                        ans+=dp[i][j]-1
            return ans
        return count(grid)+count(grid[::-1])
