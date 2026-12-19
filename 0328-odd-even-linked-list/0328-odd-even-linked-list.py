# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):

        if head is None or head.next is None:
            return head

        odd_head = head
        odd_tail = head

        even_head = head.next
        even_tail = head.next

        temp = head.next.next
        n = 3

        while temp is not None:

            if n % 2 != 0:
                odd_tail.next = temp
                odd_tail = temp

            else:
                even_tail.next = temp
                even_tail = temp

            n += 1
            temp = temp.next

        odd_tail.next = even_head
        even_tail.next = None

        return odd_head
        