class Solution:
    def replaceDigits(self, s: str) -> str:

        def shift(char,num):
            value=ord(char)+int(num)
            if value>122:
                return chr(value-97)
            else:
                return chr(value)

        res=""
        for i,char in enumerate(s):
            if "0"<=char<="9":
                res+=shift(s[i-1],char)
            else:
                res+=char
        return res
            


sol=Solution()
print(sol.replaceDigits("a1b1c1e1"))
print(sol.replaceDigits("a1b2c3d4e"))
print(sol.replaceDigits("z1"))