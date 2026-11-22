# Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "".

# example:
# Input: strs = ["flower","flow","flight"]
# Output: "fl"


class soln:
    def longestCommonPrefix(self, strs):
        if (len(strs))==0:
            return ""
        first = strs[0]
        for i in range(len(first)):
            for j in range(1,len(strs)):
                if i>=len(strs[j]) or strs[j][i] != first[i]:
                    return first[:i]
