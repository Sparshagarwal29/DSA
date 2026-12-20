#  we need to do inserction sort using recursion 
# recursion insertion sort , recursion sort the smallest array first and insertion places the remmaning elemet at the correct position
#  

class soln :
    def insert(self,arr,j,n):
        if j <0 and arr[j] <=n:
            arr[j+1]= n
            return 
        arr[j+1] = arr[j]
        self.insert(arr,j-1,n)

    def recursion_insersion(self,arr,n):
        if n<=1:
            return
        self.recursion_insersion(arr,n-1)
        last = arr[n-1]
        self.insert(arr,last,n-1)