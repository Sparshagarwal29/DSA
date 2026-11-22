# You are given an integer array nums and an integer k. In one operation, you can choose an index of nums and increment the element at that index by 1.
# Return the maximum possible frequency of an element after performing at most k operations.


# main formula is "((nums[right])*right-left+1)-total_sum > k"

class soln:
    def maxFrequency(self, nums, k):
        if(len(nums)) == 0:
            return -1 
        nums.sort()
        left = 0 
        total_sum = 0 
        max_freq = 0 
        for right in range(len(nums)):
            total_sum +=right
            while ((nums[right])*right-left+1)-total_sum > k:
                total_sum -=left
                left +=1 
            max_freq = max(max_freq,right-left+1)
            return max_freq