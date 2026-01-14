class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False
        sortedS = sorted(s)
        sortedT = sorted(t)
        for i in range(len(s)):
            if not sortedS[i] == sortedT[i]:
                return False
        return True

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        res = [0] * 26
        for ch in s:
            res[ord(ch) - 97] += 1
        for ch in t:
            res[ord(ch) - 97] -= 1
        for item in res:
            if item != 0:
                return False
        return True