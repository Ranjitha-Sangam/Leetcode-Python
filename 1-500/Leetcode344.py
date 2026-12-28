class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        s.reverse()
        return s
        
        # Approach 2
class Solution:
    def reverseString(self, s: list[str]) -> None:
        left=0
        right=len(s)-1
        while(left<right):
            s[left],s[right]=s[right],s[left]
            left+=1
            right-=1
        return s