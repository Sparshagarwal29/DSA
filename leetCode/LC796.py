# Rotate string 
#  given the two string s and goal, return true if and only if s can become goal after some number of shifts on s. A shift on s consists of moving the leftmost character of s to the rightmost position. For example, if s = "abcde", then it will be "bcdea" after one shift.



# eg -> s=  abcde  goal = cdeab , s+s = abcdeabcde  {looking closly we can see goal is presnt in s+s so yehh that the game}
# time complexity ==> O(N)  ans space is also O(N)
class soln:
    def rotateString(self,s,goal):
        if len(s) != len(goal):
            return False
        return goal in (s+s)