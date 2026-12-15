class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Approach 1
        # 1. start from 1st block. take all other blocks. keep max
        # 2. take 2nd block, iterate over all other blocks. update max if more
        # Time complexity: n**2
        
        # max=0
        # for i in range(0, len(heights)-1):
        #     for j in range(i+1,len(heights)):
        #         current_area=min(heights[i],heights[j])*(j-i)
        #         if current_area>max:
        #             max=current_area
            
                
        # return max

        # Approach 2
        # Area function: min(2 heights)* distance
        # pair wise: two pointer?
        # lets try with 2 pointers
        # compare the heights of both ends, if left is smaller, then move to the right. if right is smaller, then move the right pointer inwards
        # Discard the shorter end: its width is already at max for all remaining pairs,
# so moving it inward is the only way to potentially find a taller bottleneck.
        left = 0
        right =len(heights)-1
        max=0
        while left<=right:
            area=min(heights[left],heights[right])*(right-left)
            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
            
            if area>max:
                max=area
            

        return max





