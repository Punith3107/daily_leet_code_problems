class Solution:
    def maxProduct(self, nums):
        nums.sort()
        k=10**5
        ans=max(
            k*nums[-1]*nums[-2],
            k*nums[0]*nums[1],
            -k*nums[-1]*nums[0],
            -k*nums[0]*nums[1]
        )
        return max(ans,nums[-1]*nums[-2]*nums[-3],nums[0]*nums[1]*nums[-1],nums[0]*nums[1]*nums[2])
