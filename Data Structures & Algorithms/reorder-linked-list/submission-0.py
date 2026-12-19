# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #start, end -> second -> second to end  -> third lowest -> etc.
        #split list into halves -> second half sorted decreasing, first half sorted increasing
            # - split into half -> reverse second half - > rebuild new list
        # rebuild new linked list taking element from each half as we go

        fast = head
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        middle = slow
        #found middle
        start = middle.next
        pointer = middle.next
        middle.next = None
        prev = None
        while pointer: #starting at middle.next, reverse the remaining elements:
            nextNode = pointer.next
            pointer.next = prev
            prev = pointer
            pointer = nextNode

        #now have second half reversed, build out new linked list
        newHead = head
        first = head
        second = prev
        while first and second:
            firstNext = first.next
            secondNext = second.next
            first.next = second
            second.next = firstNext
            first = firstNext
            second = secondNext

            


            









    
