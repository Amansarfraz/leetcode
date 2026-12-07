class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                # Prefer placing a bucket to the right to potentially share with i + 2
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3
                # Otherwise, fall back to placing a bucket to the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # Surrounded on both sides
                else:
                    return -1
            else:
                i += 1
                
        return buckets
