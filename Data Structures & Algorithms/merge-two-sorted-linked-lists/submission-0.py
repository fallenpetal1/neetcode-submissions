# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode(0)
        curr = head

        c1 = list1
        c2 = list2
        while c1 is not None and c2 is not None:
            if  c1.val <= c2.val:
                curr.next = ListNode(c1.val, None)
                c1 = c1.next
            else:
                curr.next = ListNode(c2.val, None)
                c2 = c2.next
            curr = curr.next
            
        if c1 is not None:
            curr.next = c1
        elif c2 is not None:
            curr.next = c2

            
        #curr.next = None
        return head.next
            