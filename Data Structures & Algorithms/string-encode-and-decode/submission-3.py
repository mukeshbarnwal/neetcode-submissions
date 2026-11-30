class Solution:

    # def encode(self, strs: List[str]) -> str:
    #     encoded="π".join([string for string in strs])
    #     #print(encoded)
    #     return encoded

    # def decode(self, s: str) -> List[str]:
    #     # s=encoded
    #     #s=s.replace("π","")
    #     #print(s)
    #     if s=="":
    #         return [""]
    #     arr=s.split("π")
    #     return arr

    # for [] and [""], it is getting confused. 

    def encode(self, strs: List[str]) -> str:
        #encode with length and π
        
        #encoded=str(len(strs))+ "π" + "π".join(strs)
        encoded=str(len(strs)) + "π" + "π".join(strs)

        print(encoded)
        return encoded
    def decode(self, s: str) -> List[str]:
        first=s.find("π")
        print(first)
        count=int(s[:first])
        print(count)

        if count==0:
            return[]
        return s[first+1:].split("π")



