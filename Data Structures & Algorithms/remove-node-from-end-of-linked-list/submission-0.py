# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        l = 0
        while curr:
            l = l+1 
            curr = curr.next

        n = l-n+1
        prev = None
        curr = head
        c = 0

        while curr:
            c+=1
            if c == n:
                if prev is None:
                    head = curr.next
                    return head
                prev.next = curr.next
            prev = curr
            curr = curr.next
        return head