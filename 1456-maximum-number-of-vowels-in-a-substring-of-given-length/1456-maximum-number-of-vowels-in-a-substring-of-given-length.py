class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        v="aeiou"
        c=0
        maxx=0
        st=s[0:k]
        for i in range(len(st)):
            if st[i] in v:
                c+=1
        maxx=c
        for right in range(1,len(s)-k+1):
            if s[right+k-1] in v:
                c+=1
            if s[right-1] in v:
                c-=1
            maxx=max(c,maxx)
        return maxx

