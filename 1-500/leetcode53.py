class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum=0
        max_sum=nums[0]
        for i in range(len(nums)):
            current_sum +=nums[i]
            max_sum=max(current_sum,max_sum)
            if current_sum<0:
                current_sum=0

        return max_sum 


# APPROACH -- 2

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum=0
        max_sum=nums[0]
        for i in range(len(nums)):
            current_sum=max(nums[i],current_sum+nums[i])
            max_sum=max(current_sum,max_sum)
        return max_sum
