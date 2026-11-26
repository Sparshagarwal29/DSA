# find the sum of digit using recusion 


# brute force 
class soln: 
    def sumdigi(self,n):
        sum = 0 
        while n>0:
            dig = n % 10 
            sum += dig 
            n = n // 10 
        return sum


#  code with recusion

class recusion_soln:
    def sumdigit(self,,n):
        if len(n) == 0:
            return 0
        return n % 10 + self.sumdigit(n//10)
        
