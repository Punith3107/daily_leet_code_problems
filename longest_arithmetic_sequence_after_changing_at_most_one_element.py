class Solution:
    def longestArithmetic(self, nums):
        n=len(nums)
        left=[1]*n
        right=[1]*n
        diff=[0]*n
        for i in range(1,n):
            diff[i]=nums[i]-nums[i-1]
            left[i]=left[i-1]+1 if i>1 and diff[i]==diff[i-1] else 2
        for i in range(n-2,-1,-1):
            right[i]=right[i+1]+1 if i<n-2 and diff[i+1]==diff[i+2] else 2
        ans=min(n,max(left)+1)
        for i in range(1,n-1):
            d=nums[i+1]-nums[i-1]
            if d%2:
                continue
            d//=2
            l=left[i-1]
            r=right[i+1]
            if l>1 and diff[i-1]!=d:
                l=1
            if r>1 and diff[i+2]!=d:
                r=1
            ans=max(ans,l+r+1)
        return ans
