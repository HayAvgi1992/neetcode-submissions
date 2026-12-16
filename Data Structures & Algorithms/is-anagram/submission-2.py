class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagramDict = {}

        for c in s:
            anagramDict[c] = anagramDict.get(c, 0) + 1
        
        for c in t:
            anagramDict[c] = anagramDict.get(c, 0) - 1

        for val in anagramDict.values():
            if val != 0:
                return False
            
        return True