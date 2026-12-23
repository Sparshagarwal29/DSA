#  wee need to return the second largest elemet of the array 

# brute force approach is to sort the array and return the second last element but this will take O(nlogn) time complexity and O(n) space complexity 


class bruteSol:
    def BruteSort(self,nums):
        n = len(nums)
        if n< 2:
            return -1 
        sorted_nums = sorted(nums)
        largest = nums[-1]
        for i in range(n-2,-1,-1):
            if sorted_nums[i] < largest:
                return sorted_nums[i]
            return -1 
# better soln is travesing the whole array in first trasveral find the largest elemet and in the second find the second 

class bettersoln:
    def DoubleTrasversal(self,nums):
        n = len(nums)
        if n < 2:
            return -1 
        largest = nums[0]
        for i in range(1,n):
            if nums[i] > largest:
                largest = nums[i]

        seond_largest = 0 
        has_second = True
        for num in nums:
            if nums< largest:
                if not has_second or nums> seond_largest:  # we are like seeing if the number is just smaller that largest num , if we found the number we would stop so that other smaller number doesnt come 
                    seond_largest = nums
                    has_second = True
            if not has_second:
                return -1 
            return seond_largest
        


# optimal soln :
class optimalSoln:
    def singleTrasversal(self,nums):
        n = len(nums)
        if n < 2 :
            return -1 
        largest = nums[0]
        second_largest = 0 
        has_second = False 
        for i in range(1,n):
            current =  nums[i]
            if current > largest:
                second_largest = largest
                largest = current
                has_second = True
            if current < largest:
                if not has_second or current > second_largest:
                    second_largest = current 
                    has_second = True
            if not has_second:
                return -1 
            

