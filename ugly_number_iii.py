class Solution:
    def nthUglyNumber(self,n,a,b,c):
        def lcm(x,y):
            return x*y//gcd(x,y)

        def gcd(x,y):
            while y:
                x,y=y,x%y
            return x

        ab=lcm(a,b)
        ac=lcm(a,c)
        bc=lcm(b,c)
        abc=lcm(ab,c)

        low=1
        high=2*10**9

        while low<high:
            mid=(low+high)//2
            count=mid//a+mid//b+mid//c-mid//ab-mid//ac-mid//bc+mid//abc

            if count>=n:
                high=mid
            else:
                low=mid+1

        return low
