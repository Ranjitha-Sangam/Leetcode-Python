
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if(nums[i]+nums[j]==target):
                    return(i,j)

 # APPROACH 2
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dictt={}
        for i in range(len(nums)):
            val=target-nums[i]
            if val in dictt:
                return[dictt[val],i]
            dictt[nums[i]]=i
        