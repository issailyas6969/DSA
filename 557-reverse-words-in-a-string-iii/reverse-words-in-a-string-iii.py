class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        def reverse(s):
            s=list(s)
            l,r=0,len(s)-1
            while l<r:
                s[l],s[r]=s[r],s[l]
                l+=1
                r-=1
            return "".join(s)
        res=[]
        words=s.split()
        for word in words:
            res.append(reverse(word))
        return " ".join(res)