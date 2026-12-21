class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # take difference, return the maximum difference

        # Approach 1: for each element take the difference. update max. 
        # tc: n^2

        max_profit=0
        for i in range(0,len(prices)-1):
            for j in range(i,len(prices)):
                profit=prices[j]-prices[i]
                if profit>max_profit:
                    max_profit=profit
        
        return max_profit
    

                

        # Approach 2: 
        # each element, see whether elements are more than it. 
        # each element, see the max of it in the next elements. 

        # what is required for maximum profit? high sell, less buy. 
        # difference maximum between the previous and next day

        