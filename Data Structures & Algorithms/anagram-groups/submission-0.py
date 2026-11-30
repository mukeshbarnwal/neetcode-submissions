class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hashmap of key and value; key(sorted words which is unique): value is the actual word
        dict1={}
        for i in range(0,len(strs)):
            key="".join(sorted(strs[i]))
            if key not in dict1.keys():
                dict1[key]=[]
            dict1[key].append(strs[i])
        
        final=list(dict1.values())
        return final