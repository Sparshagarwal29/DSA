# reverse a string 
# Example 1:
# Input: s = ["h","e","l","l","o"]
# Output: ["o","l","l","e","h"]


class solution:
    def reverse_string(self,s):
        if(len(s)) == 0 :
            return -1 
        left = 0 
        right = len(s) -1 

        while left < right:
            s[left],s[right] = s[right],s[left]
            left +=1 
            right -=1 

class recusion_soln:
    def reverseString(self, s, left, right) -> None:
        if right is None:
            right = len(s) - 1
            
        if left >= right:
            return
            
        s[left], s[right] = s[right], s[left]
        self.reverseString(s, left + 1, right - 1)