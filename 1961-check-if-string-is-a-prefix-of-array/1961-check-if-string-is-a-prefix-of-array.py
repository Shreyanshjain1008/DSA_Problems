class Solution(object):
    def isPrefixString(self, s, words):
        str_len = len(s)
        arr_str = ''
        for i in words:
            arr_str += i
            if arr_str == s:
                return True
        return False
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        