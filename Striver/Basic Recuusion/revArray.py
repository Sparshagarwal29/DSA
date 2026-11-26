# we need to reverse an array using recursion 
# ṭime complexity --> O(N) space --> O(N)

class soln:
    def rev_array(self,arr,left,right):
        if right is None:
            right = len(arr) -1 
        if left >= right:
            return
        arr[left],arr[right] = arr[right],arr[left]
        return self.rev_array(arr,left+1,right-1)
