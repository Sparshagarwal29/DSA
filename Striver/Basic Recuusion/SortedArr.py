# we need to check wheather the array is sorter(in accending order) or not using recursion


# brute force--> without recusrion {this is optimal --> O(N)}
class soln:
    def sortedArr(self,arr):
        if len(arr) ==0 :
            return False
        for i in range(len(arr)-1):
            if arr[i]>arr[i+1]:
                return False
        return True

# with recustion 

class recusion_soln:
    def sortedArr(self,arr, i = 0 ):
        if len(arr) ==0 or len(arr) == 1:
            return True #sorted already 
        if arr[i] > arr[i+1]:
            return False
        return self.sortedArr(arr, i + 1)

