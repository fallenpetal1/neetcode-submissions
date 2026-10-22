# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        f = None
        head = f
        while l1 or l2:
            if l1 is not None and l2 is not None:
                s = l1.val + l2.val + carry
            elif l1 is None:
                s = 0 + l2.val + carry
            else:
                s = l1.val + 0 + carry
            if s < 10:
                n = ListNode(s)
                carry = 0
            else:
                n = ListNode(s%10)
                carry = int(s/10)
            if f is None:
                f = n
                head = f
            else:
                f.next = n
                f = f.next
            if l1 is not None:
                l1 = l1.next
            if l2 is not None:
                l2 = l2.next
        if carry != 0:
            f.next = ListNode(carry)
            f = f.next
            f.next = None

        f = None
        return head
