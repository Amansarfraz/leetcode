class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        ans = 0
        
        # 1. Subtract sum of all subarray minimums
        stack = []
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans -= nums[mid] * (mid - left) * (right - mid)
            stack.append(right)
            
        # 2. Add sum of all subarray maximums
        stack = []
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)
            
        return ans
