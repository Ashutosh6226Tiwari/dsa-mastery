# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:

    # for edge case 0 and 1
        if not head or not head.next :
            return True 
    # for finding mid by slow and fast pointer 
        slow = fast = head
        while fast.next and fast.next.next :
            slow = slow.next 
            fast = fast.next.next 
    # for reverse second half 
        prev = None 
        curr = slow.next 
        while curr :
            tem = curr.next 
            curr.next = prev 
            prev = curr 
            curr = tem 
    # now compare the reverse part 
        first_Half = head 
        second_half = prev 
        is_palindrome = True 
        while is_palindrome and second_half :
            if first_Half.val != second_half.val :
                is_palindrome = False 
            first_Half = first_Half.next 
            second_half = second_half.next
        return is_palindrome 















