#  it is opposite of selection sort 
# selcection sort takes the min element and push it in front it does the exact opposite by takeing the max element and pushing it  last 
# if arr[j] > arr[j+1]  -> swap them 
#  time comlexity --> O(N^2)
# works on adjacent elements    

# Brute force soln 
class soln:
    def bubble_Sort(self,arr):
        n = len(arr)
        for i in range(n-1):
            for j in range(n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j],arr[j+1] = arr[j+1],arr[j]
        return arr


