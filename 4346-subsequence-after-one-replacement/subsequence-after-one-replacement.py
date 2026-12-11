class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        m, n = len(s), len(t)
        
        if m > n:
            return False
            
        # pref[i] = earliest index in t where s[:i] finishes matching
        pref = [n] * (m + 1)
        pref[0] = -1
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j < n:
                pref[i + 1] = j
                j += 1
            else:
                break
                
        # If s is already a subsequence without any replacement
        if pref[m] < n:
            return True
            
        # suff[i] = latest index in t where s[i:] starts matching
        suff = [-1] * (m + 1)
        suff[m] = n
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break
                
        # Check if replacing s[i] leaves at least 1 character in t between pref[i] and suff[i+1]
        for i in range(m):
            if pref[i] < n and suff[i + 1] > -1:
                if pref[i] + 1 < suff[i + 1]:
                    return True
                    
        return False
