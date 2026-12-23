class Solution:
    def isValid(self, s: str) -> bool:
        # (()), [{}], [[]]{}, {[}] no
        # Approach 1: 
        # take set of open brackets, and closed brackets
        # find open brackets in the string and add it to a list?
        # find closed brackets in the string, add it to a list

        # what is a stack? stack is lifo data structure. 
        # last in first out. 
        # jo last jata hai, wo pehle nikalta hai. 
        # last plate dala to, wo pehle hata sakte hai

        # how to fit this here?
        # ([{}])
        # jo last open bracket hai, uska closed bracket hona chahiye
        # fir uske pehle ka open bracket, uska closed bracket hona chahiye

        # how to use stack... like a list. initialize

        # to match open and close brackets, instead of if else, use a dictionary
        # {"(":")","{":"}","[":"]"}

        # add in stack only open brackets.
        # jaise closed bracket aaya, check kro last open bracket. 
        # agar open bracket nahi he (means stack is empty), to valid nahi he, 
        # return false. 

        # agar open bracket hai, to check ki mapping me same hai ya nahi,
        # agar same hai to, open bracket hata do from stack. 
        # check kro previous open bracket, next closed... aise krte raho 
        # till stack is empty 
        
        mapping={"(":")","{":"}","[":"]"}

        stack=[]
        for i in range(0,len(s)):
            if s[i] in mapping.keys(): #open bracket
                stack.append(s[i])
            if s[i] in mapping.values(): # closed bracket
                if not stack:
                    return False # if the string starts with a closing bracket (like s = ")" or s = "())"), stack will be empty when Python reaches stack[-1]
                if s[i]==mapping[stack[-1]]: #uska hi mapping hona chahiye 
                    stack.pop()
                else:
                    return False
        if len(stack)==0:
            return True
        
        if stack: # if stack is not empty
            return False