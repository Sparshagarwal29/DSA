# selection sort --> we select the mim element , arrange in accending order 

# step 1: get the min element from the array 
# step 2: swap the min element with the first element of the array
# step 3: repeat the process for the remaining elements of the array

# eg : --[64, 25, 12, 22, 11]

# time complexity --> O(N^2)
class SelectionSort:
    def selection_sort(self, arr):
        n = len(arr)  
        for i in range(n-1):
            min_index = i 
            for j in range(i+1,n):
                if arr[j]<arr[min_index]:
                    min_index = j 
            if min_index != i:
                arr[i],arr[min_index] = arr[min_index],arr[i]
            return arr 
        
