# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head:
            current_el = head
            elems = []
            while current_el:
                elems.append(current_el)
                current_el = current_el.next

            head = elems.pop()
            current_el = head
            
            while elems:
                current_el.next = elems.pop()
                current_el = current_el.next
            current_el.next = None


            
            
        
            
        