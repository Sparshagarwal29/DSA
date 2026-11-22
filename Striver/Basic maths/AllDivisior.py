# Brute force  time complexity O(n)
class soln:
    def alldivisors(self,n):
        for i in range(1,n+1):
            if n % i == 0 :
                print(i)



# optimal approch time complexity O(sqrt(n))


class optimalson:
  m = int(input("Enter a number: "))  # 
  def alldivisors(self,m):
    i = 1 
    while i * i <= m: 
        if m % i == 0 :
            print(i)
            if i != m // i: 
                print(m // i )
        i +=1 
        