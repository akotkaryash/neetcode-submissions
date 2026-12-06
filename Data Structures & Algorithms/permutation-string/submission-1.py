from collections import Counter
from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)

        if n2 < n1:
            return False
        
        dict1 = [0] * 26
        for ch in s1:
            dict1[ord(ch) - ord('a')] += 1

        dict2 = [0] * 26

        for i in range(n1):
            dict2[ord(s2[i]) - ord('a')] += 1

        if dict1 == dict2:
            return True
        
        print(dict1, "--------")
        left = 0
        for right in range(n1, n2):
            dict2[ord(s2[left]) - ord('a')] -= 1
            dict2[ord(s2[right]) - ord('a')] += 1

            print(dict2, left, right)
            if self.comparedict(dict1, dict2):
                return True
            left += 1
        
        return False
    
    def comparedict(self, dict1: List, dict2: List) -> bool:

        for i in range(26):
            if dict1[i] != dict2[i]:
                return False
        
        return True

















