#  we need to rotate the array by kth palace 

# brute force --> time complexity is O(N*K) and space is O(1)
class BruteSoln:
    def leftRotate(self,nums,k):
        n = len(nums)
        if n <=1:
            return
        if k > n:
             k = k % n 
        for _ in range(k):
            first = nums[0]
            for i in range(1,n):
                nums[i-1] = nums[i]
            nums[n-1] = first


# better soln --> store the first ficed k elemet in tem arr 
class bettersoln:
    def leftRotate(self,nums,k):
        n = len(nums)
        if n < 1:
            return
        temp = nums[:k]
        for i in range(k,n):
            nums[i-k] = nums[i]
        for i in range(k):
            nums[n-k+i] = temp[i] 

# optimal soln --> two pointer approch 

class optimalSoln:
    def reverse(self,nums,left,right):
        while left < right:
            nums[left],nums[right] = nums[right],nums[left]
            left +=1 
            right -=1 
    def leftRotate(self,nums,k):
        n = len(nums)
        if n <=1:
            return
        if k> n :
            k %=n
        if k ==0 :
            return 
        self.reverse(nums,0,k-1)
        self.reverse(nums,k,n-1)
        self.reverse(nums,0,n-1)