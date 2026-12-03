# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        # edge case 
        if not head or not head.next :
            return head 

        dummy = ListNode(0 , next= head)
        slow = dummy 
        fast = head 
        
        #for finding middle 
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # skip the middle 
        slow.next = slow.next.next 
        return dummy.next



    










