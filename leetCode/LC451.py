# Given a string s, sort it in decreasing order based on the frequency of the characters. The frequency of a character is the number of times it appears in the string.
# Return the sorted string. If there are multiple answers, return any of them

#  this line is used for sorting any python dic -->  
# "hash_map = dict(sorted(hash_map.items(),key=lambda item: item[1],reverse=True ))"


# breute force method --> time complexity --> O(N log N)

class Solution:
    def frequencySort(self, s: str):
        if len(s) == 0 :
            return ""
        hash_map = {}
        for i in range(len(s)):
            hash_map[s[i]] = hash_map.get(s[i],0)+1
        hash_map = dict(sorted(hash_map.items(),key=lambda item: item[1],reverse=True ))
        result = []
        for character,count in hash_map.items():
            result.append(character * count)
        return "".join(result)



# optimal soln 

class optimalSoln:
    def frequencySort(Self,s):
        if len(s) == 0:
            return ""
        hash_map = {}
        for i in range(len(s)):
            hash_map[s[i]] = hash_map.get(s[i],0)+1 
        bucket = [[] for _ in range(len(s))]
        for character,count in hash_map.items():
            bucket[count].append(character)
        result = []
        for freq in range(len(s),0,-1):
            for char in bucket[freq]:
                result.append(char * freq)
        return "".join(result) 
