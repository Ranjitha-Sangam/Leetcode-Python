class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n=len(nums)
        k=1
        for i in range(1,n):
            if nums[i]!=nums[i-1]:
                nums[k]=nums[i]
                k+=1
        return k


# APPROACH - 2
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        unique = sorted(set(nums))

        for i in range(len(unique)):
            nums[i] = unique[i]

        return len(unique)