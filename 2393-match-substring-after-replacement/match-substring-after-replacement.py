class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        allowed = set((old, new) for old, new in mappings)
        n, m = len(s), len(sub)
        
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if s[i + j] != sub[j] and (sub[j], s[i + j]) not in allowed:
                    match = False
                    break
            if match:
                return True
                
        return False
