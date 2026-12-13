class Solution:
    def replaceDigits(self, s: str) -> str:
        size = len(s) 
        if size == 1:
            return s

        ans = ""
        for i in range(1,size,2):
            ans += s[i-1]
            ans += chr(  ord(s[i-1])+int(s[i]))
        
        if size%2 !=0:
            ans += s[-1]

        return ans
