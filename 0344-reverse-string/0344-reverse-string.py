class Solution(object):
    def reverseString(self, s):
        left = 0
        right = len(s) - 1
        while left <= right:
            s[right], s[left] = s[left], s[right]
            left += 1
            right -= 1
        return s


        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        