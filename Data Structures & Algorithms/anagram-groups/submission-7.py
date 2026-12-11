class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        NewChars = ["".join(sorted(s)) for s in strs]
        temp = {}

        for i in range(len(strs)):
            temp.setdefault(NewChars[i], []).append(strs[i])

        res = list(temp.values())

        return res