class Solution:    
    def check(self, org: List, dup: List) -> bool:
        for i in range(128):
            if org[i] > dup[i]:
                return False
        return True

    def minWindow(self, s: str, t: str) -> str:
        
        n1 = len(s)
        n2 = len(t)

        if n2 > n1:
            return ''

        dt = [0] * 128
        for ch in t:
            dt[ord(ch)] += 1
        
        
        left = 0

        sr = float("inf")
        result = [0, 0]

        need = sum(1 for count in dt if count > 0)
        have = 0

        ds = [0] * 128
        for right, ch in enumerate(s):
            ds[ord(ch)] += 1

            if dt[ord(ch)] > 0 and dt[ord(ch)] == ds[ord(ch)]:
                have += 1

            while have == need:
                if sr > (right - left):
                    sr = right - left
                    result = [left, right]
                
                if dt[ord(s[left])] > 0 and dt[ord(s[left])] == ds[ord(s[left])]:
                    have -= 1
                
                ds[ord(s[left])] -= 1
                left += 1

        if sr == float("inf"):
            return ""

        return s[result[0]:result[1] + 1]


            









