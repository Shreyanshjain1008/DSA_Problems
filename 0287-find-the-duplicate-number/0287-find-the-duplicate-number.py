
class Solution(object):
    def findDuplicate(self, nums):
        slow = fast = nums[0]

        # Phase 1: Find the intersection point
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # Phase 2: Find the starting point of the cycle
        slow = nums[0]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
            
        """
        :type nums: List[int]
        :rtype: int
        """
        