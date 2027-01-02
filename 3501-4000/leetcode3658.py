class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        sumEven=0
        sumOdd=0
        gcd=1
        for i in range(n):
            sumEven+=2*i+2
            sumOdd+=2*i+1
        for i in range(1, min(sumEven, sumOdd)+1):
            if sumEven % i == 0 and sumOdd % i == 0:
                gcd = i
        return gcd


#APPROACH -2 
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        return n

""" There is actually a mathematical shortcut:
- Sum of first n odd numbers = \(n^2\)
- Sum of first n even numbers = \(n(n+1)\)
Their GCD is always n.
"""