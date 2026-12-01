class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Prove that we are in a cycle by using tortoise and hare soulution
        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        # Find the duplicate
        fast = nums[0]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        
        return fast