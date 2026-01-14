class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        characterTable = {}
        start,end = 0 , 1
        characterTable[s[start]] = start
        maxLength = 0
        while end < len(s):
            if s[end] in characterTable:
                maxLength = maxLength if (end - start) < maxLength else (end - start)
                newStart = characterTable[s[end]] + 1
                while start < newStart:
                    characterTable.pop(s[start])
                    start += 1    
            characterTable[s[end]] = end
            end += 1
        maxLength = maxLength if (end - start) < maxLength else (end - start)
        return maxLength


            
        