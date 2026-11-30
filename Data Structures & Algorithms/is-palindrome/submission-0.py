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
        s=s.lower()
        s="".join(c for c in s if c.isalnum())
        left =0
        right =len(s)-1
        while (left<right):
            if s[left]!=s[right]:
                return False
            left+=1
            right-=1
        return True
        #tabbat





