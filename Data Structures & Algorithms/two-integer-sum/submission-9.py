class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
     num = []
     while num != target:
        for i in range(len(nums)):
         for j in range(1 , len(nums)):
            if nums[i] + nums[j] == target and i != j:
              num.append(i)
              num.append(j)
              return num
            
    