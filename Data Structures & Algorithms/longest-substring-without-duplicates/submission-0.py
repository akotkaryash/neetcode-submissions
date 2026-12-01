class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        check = set()
        left = 0
        right = 0
        result = 0

        while right < n:
            r = s[right]
            if r not in check:
                result = max(result, right-left+1)
            else:
                while r in check:
                    l = s[left]
                    check.remove(l)
                    left += 1
            check.add(r)
            right += 1
        
        return result
            
                

        