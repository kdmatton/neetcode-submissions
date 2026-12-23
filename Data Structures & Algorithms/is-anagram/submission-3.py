class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countMap = {}

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            if s[i] not in countMap:
                countMap[s[i]] = -1
            else:
                countMap[s[i]] -= 1

            if t[i] not in countMap:
                countMap[t[i]] = 1
            else:
                countMap[t[i]] += 1

        for key in countMap.values():
            if key != 0:
                return False
        return True

