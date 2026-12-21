class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # take difference, return the maximum difference

        # Approach 1: for each element take the difference. update max. 
        # tc: n^2

        # max_profit=0
        # for i in range(0,len(prices)-1):
        #     for j in range(i,len(prices)):
        #         profit=prices[j]-prices[i]
        #         if profit>max_profit:
        #             max_profit=profit
        
        # return max_profit
        # THIS WORKED

                

        # Approach 2: 
        # each element, see whether elements are more than it. 
        # each element, see the max of it in the next elements. 

        # what is required for maximum profit? high sell, less buy. 
        # difference maximum between the previous and next day

        # How about checking the price currently, update the minimum price,
        # take the difference between the current price and next, update the
        # max profit. 
        # two steps: first find the minimum valley in the sets. next find the maximum height you can see from this valley. minimum valley ke lie you need to find the minimum as you traverse. for maximum height, you need to find the maximum difference with respect to the minimum element. 

        min_price=101 # or prices[0]
        max_profit=0
        for i in range(0, len(prices)-1):
            price=prices[i]
            if price<min_price:
                min_price=price
            current_profit= prices[i+1]-min_price

            if current_profit>max_profit: 
                max_profit=current_profit
        return max_profit










        