class Solution:
    def fib(self, n: int) -> int:
        if n==0 or n==1:
            return n
        n1=0
        n2=1
        sum=0
        # for i in range(1,n):
        for i in range(n-1):
            sum=n1+n2
            n1=n2
            n2=sum
        return sum