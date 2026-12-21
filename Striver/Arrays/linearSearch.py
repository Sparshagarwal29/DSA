#  we get the array , the target we need to give the output of the array element , were the element is, index postion 


# time complexity ==> O(n) and space complexity is O(1)
class soln:
    def linearSearch(self,nums,target):

        for i in range(len(nums)):
            if nums[i] == target:
                return i 
        return -1 