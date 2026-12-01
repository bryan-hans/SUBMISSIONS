# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find the middle of the linked list
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # After middle is found, reverse the second half   
        second = slow.next
        slow.next = None
        prev = None 

        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        # Rotate through both lists 
        first, second = head, temp

        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2
        




        