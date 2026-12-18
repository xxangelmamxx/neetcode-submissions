class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_hash = {}
        t_hash = {}

        if len(s) != len(t):
            return False

        for i in s:
            s_hash[i] = s_hash.setdefault(i, 0) + 1

        for i in t:
            t_hash[i] = t_hash.setdefault(i, 0) + 1

        return t_hash == s_hash