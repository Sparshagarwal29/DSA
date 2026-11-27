# we need to get the nth fibonacci number using recursion

# brute force -- time complexity --> O(2^N)  --> this is know as exponinal in nature 
class soln:
    def fibo(self,n):
        if n == 0:
            return 0 
        if n ==1 :
            return 1
        return self.fibo(n-1)+self.fibo(n-2)