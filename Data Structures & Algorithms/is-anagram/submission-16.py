class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        resultDict = {}

        for i in range(len(s)):
            if s[i] in resultDict:
                resultDict[s[i]] += 1
            else:
                resultDict[s[i]] = 1

            if t[i] in resultDict:
                resultDict[t[i]] -= 1
            else:
                resultDict[t[i]] = -1

        return all(n == 0 for n in resultDict.values())