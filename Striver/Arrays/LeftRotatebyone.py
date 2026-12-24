# input -- [1,2,3,4,5,6,7]
# output -- [2,3,4,5,6,7,1]


# brute force soln -->
class bruteSoln:
    def gettingtheelemet(self,nums):
        n = len(nums)
        if n <= 1:
            return 
        temp = [0] * n 
        for i in range(1,n):
            temp[i-1] = nums[i]
        nums[n-1] = nums[0]
        for j in range(n):
            nums[j] = temp[j]
#  optimal soln  --> time complexity is O(N) and space comeplxity is O(1)
class optimalSoln:
    def gettingtheelemet(self,nums):
        first = nums[0]
        n = len(nums)
        if n <= 1:
            return 
        for i in range(1,n):
            nums[i-1] = nums[i]
        nums[n-1] = first

# 