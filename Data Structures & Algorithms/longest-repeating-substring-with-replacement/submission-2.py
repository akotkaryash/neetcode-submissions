from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        result = 0
        d = defaultdict(int)
        n = len(s)
        left = 0
        right = 0
        max_repeat = 0

        while right < n:
            ch = s[right]
            d[ch] += 1
            max_repeat = max(max_repeat, d[ch])

            l = right - left + 1
            others = l - max_repeat
            if others <= k:
                result = max(result, l)
            else:
                d[s[left]] -= 1
                if s[left] == ch:
                    max_repeat = max(d.values())
                
                left += 1

            right += 1
        return result


        

        
        
        