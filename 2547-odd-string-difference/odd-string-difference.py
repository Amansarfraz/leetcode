class Solution(object):
    def oddString(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        def get_diff(w):
            return tuple(ord(w[i + 1]) - ord(w[i]) for i in range(len(w) - 1))

        d0 = get_diff(words[0])
        d1 = get_diff(words[1])
        d2 = get_diff(words[2])

        if d0 != d1:
            return words[1] if d0 == d2 else words[0]

        for w in words[2:]:
            if get_diff(w) != d0:
                return w
