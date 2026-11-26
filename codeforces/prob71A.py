# .if a word is way to long we need to first write the first letter of the word aand last letter of the word at last then the number of words in beeten first and last letter in the middle 


class soln:
    def abrivation(self,s):
        if len(s)>10:
            return f"{s[0]}{len(s)-2}{s[-1]}"
        return s
    
