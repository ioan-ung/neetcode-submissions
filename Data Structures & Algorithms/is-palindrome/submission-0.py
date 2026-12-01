class Solution:
    def isPalindrome(self, s: str) -> bool:
        cuvinte=s.split()
        sirLitere="".join(["".join(filter(str.isalnum,cuv)).lower() for cuv in cuvinte])

        return sirLitere==sirLitere[::-1]