# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        s = head
        f = head
        if head is None:
            return False
        while curr:
            s = s.next
            if f is not None and f.next is not None:
                f = f.next.next
            else:
                return False
            if s == f:
                return True
            if curr.next is None:
                return False
            curr = curr.next