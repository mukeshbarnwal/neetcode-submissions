class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        count_zero=nums.count(0) 
        if count_zero>1: # more than 1 zero: product except self will be 0
            return [0]*len(nums)
        
        if count_zero==0:
            prev=1
            for i in range(0, len(nums)):
                prod=prev*nums[i]
                prev=prod
            return [prod//j for j in nums]


        if count_zero==1:
            prev=1
            for i in range(0, len(nums)):
                if nums[i]!=0:
                    prod=prev*nums[i]
                    prev=prod
                else: 
                    continue
                
            return [prod if j==0 else 0 for j in nums]


# Learnings: understand the problem properly
        