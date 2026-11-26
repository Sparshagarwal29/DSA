# The translation from the Berland language into the Birland language is not an easy task. Those languages are very similar: a Berlandish word differs from a Birlandish word with the same meaning a little: it is spelled (and pronounced) reversely. For example, a Berlandish word code corresponds to a Birlandish word edoc. However, making a mistake during the "translation" is easy. Vasya translated the word s from Berlandish into Birlandish as t. Help him: find out if he translated the word correctly.
# Input
# The first line contains word s, the second line contains word t. The words consist of lowercase Latin letters. The input data do not contain unnecessary spaces. The words are not empty and their lengths do not exceed 100 symbols.
# Output
# If the word t is a word s, written reversely, print YES, otherwise print NO.




#  in simple terms reverse the string S and check if it is equal to string T or not. If yes print YES else print NO


class soln:
    def reverse_string(self,s,t):
        if len(s) != len(t):
            return "NO"
        if len(s) == 0:
            return "NO"
        left = 0 
        right = len(s)-1
        while left < right:
            if s[left] != t[right]:
                return "NO"
            left += 1 
            right -=1
        return "YES"