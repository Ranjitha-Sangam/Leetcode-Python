class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        peakSum=0
        valleySum=0
        n=len(nums)
        for i in range(n):
            if i>0 and i<n-1:
                if nums[i] >nums[i-1] and nums[i] >nums[i+1]:
                    peakSum+=nums[i]
                elif nums[i] <nums[i-1] and nums[i] <nums[i+1]:
                    valleySum+=nums[i]
        return peakSum-valleySum

        