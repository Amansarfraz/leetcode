class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark intervals illuminated by existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Greedily illuminate any unlit positions from left to right
        added = 0
        curr_lit = 0
        i = 0
        while i < n:
            curr_lit += diff[i]
            if curr_lit == 0:
                # Place a new bulb at i + 1 to cover [i, i + 2]
                added += 1
                # Advance prefix sum across the skipped indices (i + 1, i + 2)
                if i + 1 < n:
                    curr_lit += diff[i + 1]
                if i + 2 < n:
                    curr_lit += diff[i + 2]
                i += 3
            else:
                i += 1

        return added
