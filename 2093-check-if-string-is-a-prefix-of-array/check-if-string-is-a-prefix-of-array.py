class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        curr = []
        curr_len = 0
        target_len = len(s)
        
        for w in words:
            curr.append(w)
            curr_len += len(w)
            
            if curr_len == target_len:
                return "".join(curr) == s
            elif curr_len > target_len:
                return False
                
        return False
