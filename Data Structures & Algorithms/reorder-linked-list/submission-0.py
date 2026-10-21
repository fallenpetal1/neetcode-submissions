# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None or head.next is None:
            return
        s = head
        f = head.next

        while s is not None:
            s = s.next
            if f is None or f.next is None or f.next.next is None:
                break
            f = f.next.next

        secondHead = s.next
        s.next = None
        currS = secondHead
        prev = None
        while currS:
            tmp = currS.next
            currS.next = prev
            prev = currS
            currS = tmp
        
        secondHead = prev
        curr = head
        currS = secondHead
        while currS:
            tmp = curr.next
            curr.next = currS
            curr = tmp
            if currS is None:
                return
            tmp2 = currS.next
            currS.next = tmp
            currS = tmp2

        return
