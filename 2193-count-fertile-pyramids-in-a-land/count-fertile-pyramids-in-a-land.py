class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count(mat):
            m, n = len(mat), len(mat[0])
            dp = [row[:] for row in mat]
            total = 0
            
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        total += dp[r][c] - 1
            return total

        return count(grid) + count(grid[::-1])
