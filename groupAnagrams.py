# sort + loop
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strsDict = {}
        if len(strs) == 1:
            return [strs]
        res = []
        for i in range(len(strs)):
            strsDict[i] = ''.join(sorted(strs[i]))
        strsDict = sorted(strsDict.items(), key=lambda x: x[1])

        i = 0
        while i < len(strsDict): # using for loop can't manipulate i
            group = []
            group.append(strs[strsDict[i][0]])
            while i + 1 < len(strsDict) and strsDict[i][1] == strsDict[i+1][1]: # find adj element same as itself
                i += 1
                group.append(strs[strsDict[i][0]])
            res.append(group)
            i += 1
        return res
        

        