class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 3:
            return n

        # left[i]: longest arithmetic subarray ending at i
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # right[i]: longest arithmetic subarray starting at i
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            # Case 1: Extend the arithmetic subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Case 2: Extend the arithmetic subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, 1 + right[i + 1])

            # Case 3: Bridge nums[i - 1] and nums[i + 1] by replacing nums[i]
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                L = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                R = right[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                ans = max(ans, L + 1 + R)

        return ans
