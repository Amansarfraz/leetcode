class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n1, n2 = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            state = (i, j, diff)
            if state in memo:
                return memo[state]

            if i == n1 and j == n2:
                return diff == 0

            # If s1[i] is a digit, expand all possible 1-to-3 digit numbers
            if i < n1 and s1[i].isdigit():
                val = 0
                for k in range(i, min(n1, i + 3)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False

            # If s2[j] is a digit, expand all possible 1-to-3 digit numbers
            if j < n2 and s2[j].isdigit():
                val = 0
                for k in range(j, min(n2, j + 3)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        memo[state] = True
                        return True
                memo[state] = False
                return False

            # Both current positions (if in bounds) are letters
            if diff > 0:
                if j < n2 and dfs(i, j + 1, diff - 1):
                    memo[state] = True
                    return True
            elif diff < 0:
                if i < n1 and dfs(i + 1, j, diff + 1):
                    memo[state] = True
                    return True
            else:
                if i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0):
                    memo[state] = True
                    return True

            memo[state] = False
            return False

        return dfs(0, 0, 0)
