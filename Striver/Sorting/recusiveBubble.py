# we are going to do bubble sort using recursion
class soln:
    def bubble_sort_helper(self,arr,n):
        if n <= 1:
            return
        for i in range(n-1):
            if arr[i] > arr[i+1] :
                arr[i],arr[i+1] = arr[i+1],arr[i]
        self.bubble_sort_helper(arr,n-1)
    def bubble_Sort(self,arr):
        n= len(arr)
        self.bubble_sort_helper(arr,n)
        return arr