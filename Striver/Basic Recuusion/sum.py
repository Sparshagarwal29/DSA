class soln:
    def SUM(self,n):
        if n ==0 :
            return 0
        return self.SUM(n-1) + n 