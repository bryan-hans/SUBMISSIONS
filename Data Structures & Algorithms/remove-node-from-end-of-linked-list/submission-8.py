# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        # Keep moving the right pointer until n = 0
        while n > 0 and right:
            right = right.next
            n -= 1
        
        # Keep moving both left and right pointer until right reaches end
        while right:
            left = left.next
            right = right.next
        
        # Set the left pointer to skip over the next node
        left.next = left.next.next

        return dummy.next
