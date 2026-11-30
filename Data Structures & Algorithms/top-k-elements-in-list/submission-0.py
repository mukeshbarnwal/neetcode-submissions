class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # convert into hashmap number: count
        # sort the count, take the first k elements
        #Approach 1:
        dict_num_count={}

        for i in range(0,len(nums)):
            if nums[i] not in dict_num_count.keys():
                dict_num_count[nums[i]]=0
            dict_num_count[nums[i]]+=1
        
        sorted_by_keys=sorted(dict_num_count.items(),
                                key=lambda x:x[1],
                                reverse=True) #in key you ask sorted to sort it by this. lambda will take each pair and return the second element of the pair

        return [x[0] for x in sorted_by_keys[:k]]

