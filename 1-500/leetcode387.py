# class Solution:
#     def firstUniqChar(self, s: str) -> int:
#         listt=[0] * 26
#         for i in range(len(s)):
#             listt[ord(s[i])-ord('a')]+=1
#         for i in range(len(s)):
#             if listt[ord(s[i])-ord('a')]==1:
#                 return i
#         return -1

# APPROACH -- 2
# class Solution:
#     def firstUniqChar(self, s: str) -> int:
#         for i in range(len(s)):
#             if s.count(s[i])==1:
#                 return i
#         return -1

# APPPROACH -3 
class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq={}
        for c in s:
            freq[c]=freq.get(c,0)+1
        for i in range(len(s)):
            if freq[s[i]]==1:
                return i
        return -1

