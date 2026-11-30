class Solution:
    def isPalindrome(self, s: str) -> bool:
        # s=s.lower()
        # s=s.strip(" ")
        # Approach 1: suse isalnum to check if the char is alphanum
        # s=s.lower()
        # s="".join(c for c in s if c.isalnum())
        # i=0
        # length=len(s)

        # while (i<length/2):
        #     if s[i]!=s[length-i-1]:
        #         return False
        #     i+=1
        # return True

        # Approach 2
        # use two pointer approach: take two pointers left and right
        # move the left to the right
        # move the right to the left
        # check both matches until left becomes more than right

        # but this approach would take O(n) space as a new string s is created
        # with join 
        # s=s.lower()
        # s="".join(c for c in s if c.isalnum()) # this assigns a new string s
        # left=0
        # right =len(s)-1
        # while (left<right):
        #     if s[left]!=s[right]:
        #         return False
        #     left+=1
        #     right-=1
        # return True
        # #tabbat

        #Approach 3: reduce the space to O(1), solve as you go across the string
        left=0
        right =len(s)-1
        while left<right:
            if s[left].isalnum() is not True:
                left+=1
            elif s[right].isalnum() is not True:
                right-=1

            elif s[left].lower()!=s[right].lower():
                return False
            else:
                left+=1
                right-=1

        return True
            
            
# Link: https://chatgpt.com/c/6b0c5bab-9dcc-83ee-ac3a-058a15d4b98a













