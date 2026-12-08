class Solution:
    def minimumAverageDifference(self, nums):
        n=len(nums)
        total=sum(nums)
        left=0
        best=float('inf')
        ans=0
        for i in range(n):
            left+=nums[i]
            right=total-left
            a=left//(i+1)
            b=right//(n-i-1) if i<n-1 else 0
            diff=abs(a-b)
            if diff<best:
                best=diff
                ans=i
        return ans
