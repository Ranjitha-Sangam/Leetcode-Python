class Solution:
    def isPalindrome(self, x: int) -> bool:
        temp=x
        if x<0 or (x%10==0 and x!=0):
            return False

        reverse=0
        while(x>0):
            last=x%10
            reverse=reverse * 10 + last
            x=x//10
        return reverse == temp 
        

# Approach - 2
class Solution:
    def isPalindrome(self, x: int) -> bool:
        s=str(x)
        v=s[::-1]
        return v==s

# Approach- 3

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0 or (x%10==0 and x!=0):
            return False
        reverseHalf=0

        while x>reverseHalf:
            reverseHalf=reverseHalf * 10 + x% 10
            x=x//10
        return x==reverseHalf or x==reverseHalf //10