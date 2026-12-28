class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        freq=[0] * 26
        # ord used to convert for ASCII
        for i in range(len(s)):
            freq[ord(s[i]) - ord('a') ]+=1
            freq[ord(t[i]) - ord('a')] -=1

        for i in range(len(freq)):
            if freq[i]!=0:
                return False
        return True

# APPROACH - 2
from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)
        