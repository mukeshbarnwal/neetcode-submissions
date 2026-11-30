class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two pointer logic would work for sorted array; 
        # if we sort, then elements will shift and the index of the 
        # element will change
        # nums=sorted(nums)
        # left=0
        # right=len(nums)-1
        # arr=[0]*2
        # while left<right:
        #     if nums[left]+nums[right]==target:
        #         arr[0]=left
        #         arr[1]=right
        #         return arr
        #     elif nums[left]+nums[right]>target:
        #         right-=1
        #     else:
        #         left+=1
        
        # # hashmap
        # for i in range(0,len(nums)):
        #     diff=target-nums[i]
        #     if diff in nums[i:len(nums)]:
        #         return  
        #         # we will not know the index of the second element        

        seen={}
        for i in range(0,len(nums)):
            diff=target-nums[i]
            if diff in seen:
                return [seen[diff],i]
            else:
                seen[nums[i]]=i
            
        



