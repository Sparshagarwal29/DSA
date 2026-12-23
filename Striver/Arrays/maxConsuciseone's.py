# a binnary array is given we need to find the maximum number of ones in an order 


# brute force soln , time complexity is O(n^3) and space is O(1)
class Brutesoln:
    def everyElement(self,arr):
        n = len(arr)
        max_len = 0 
        for i in range(n): # starting of every sub array 
            for j in range(i,n):
                is_valid = True
                for index in range(i,j+1):
                    if arr[index] ==0 :
                        is_valid = False
                if is_valid:
                    max_len = max(max_len,j-i+1)
            return max_len


# better soln   , if we found zero we are stoping  time complexity is O(n^2) ans space is O(1)

class betterSoln:
    def skip_Zero(self,arr):
        n = len(arr)
        max_len =0 
        for i in range(n):
            if arr[i] == 0:
                continue
            curr_len =0 
            for j in range(i,n):
                if arr[i] ==0:
                    break
                curr_len +=1 
                max_len = max(max_len,curr_len)
        return max_len

# optimal soln '
# time complexity is O(N) and space is O(1)
class optimalsoln:
    def count_directly(self,arr):
        curr_len = 0 
        max_len =0 
        for num in arr:
            if num ==1 :
                curr_len +=1 
                max_len = max(max_len,curr_len)
        else:
            curr_len = 0 
        return max_len