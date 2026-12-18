# time complexity is 0(n^2) and space complexity is O(1)
# pick up a pivot(any element no particular rule ) 
# put that pivot in the sorted place of the array 
#  make the smaller elemet towards left and larger towards the right of pivot 


class solntion :
    def quick_sort(self,arr,low,high):
        n = len(arr)
        if (low< high):
           position =  self.pivot(arr,low,high)
           self.quick_sort(arr,low,position-1)
           self.quick_sort(arr, position+1,high)
           
    def pivot(self,arr,low,high):
        pivot = arr[low]
        i = low 
        j = high 
        while i < j :
            while arr[i] <= arr[pivot] and i <= high-1:  # remmebr we need to do high -1 
                i +=1 
                while arr[j] > arr[pivot] and j >= low+1: # remmber we need to do low +1 
                    j -=1 
                if i < j :
                    arr[i],arr[j] = arr[j],arr[i]
            arr[low],arr[j] = arr[low],arr[j]
        return j 