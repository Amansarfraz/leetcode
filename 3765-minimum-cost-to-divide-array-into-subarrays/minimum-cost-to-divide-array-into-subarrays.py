class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        
        # dp[r]: min cost to partition prefix nums[0..r-1]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            pn_r = pref_nums[r]
            pc_r = pref_cost[r]
            for l in range(r):
                curr = dp[l] + pn_r * (pc_r - pref_cost[l]) + k * (total_cost - pref_cost[l])
                if curr < dp[r]:
                    dp[r] = curr
                    
        return dp[n]
