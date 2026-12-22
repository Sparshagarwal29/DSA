#  given an array find the largest number in the array
 
#  brute force --> time complexity --> O(N log N ) and space complexity --> O(N)
class sol:
    def bruteLargest(self,nums):
        sorted_nums= sorted(nums)
        return sorted_nums[-1]



# optimal soln {Time complexity ==> O(n) and space is O(1)}
class soln :
    def optimalLargest(self,nums):
        largest = nums[0]
        for i in range(len(nums)):
            if nums[i] >= nums[i+1]:
                largest = nums[i]
            else:
                largest = nums[i+1]