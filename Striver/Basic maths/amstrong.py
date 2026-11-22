# armstrong number is a number that is equal to the sum of its own digits raised to the power of the number of digits. For example, 153 is an Armstrong number because 1^3 + 5^3 + 3^3 = 153.

class soln:
    n = int(input("enter the number"))
    def armstrong(self,n):
        dubli = n 
        count = len(str(n))
        sum =  0 
        while n > 0 : 
            dig = n % 10 
            sum += dig ** count 
            n = n // 10 

        if (sum == dubli):
            print("Armstrong number")
        else:
            print("Not Armstrong number")


