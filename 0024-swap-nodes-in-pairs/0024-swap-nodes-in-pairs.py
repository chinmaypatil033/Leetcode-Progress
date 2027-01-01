# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy=ListNode(0)
        dummy.next=head
        current=dummy

        while current.next is not None and current.next.next is not None:
            first=current.next
            second=current.next.next

            current.next=second
            first.next=second.next
            second.next=first


            current=first
        return dummy.next    
        