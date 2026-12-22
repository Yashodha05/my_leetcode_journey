class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        l=0
        r=len(s)-1

        while l<=r and s[l]==' ':
            l=l+1
        while r>=1 and s[r]==' ':
            r=r-1

        sb=[]
        while l<=r:
            if s[l]!=' ':
                sb.append(s[l])
            elif sb[-1]!=' ':
                sb.append(' ')
            
            l=l+1

        def reverse_range(left, right):
            while left<right:
                sb[left], sb[right]=sb[right], sb[left]
                left=left+1
                right=right-1

            
        reverse_range(0, len(sb)-1)

        start=0
        for end in range(len(sb)+1):
            if end==len(sb) or sb[end]==' ':
                reverse_range(start, end-1)
                start=end+1
            
        return "".join(sb)
