# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        extra = 0
        l3 = []
        while l1 or l2 or extra:
            t1= l1.val if l1 else 0
            t2= l2.val if l2 else 0
            total = t1+t2+extra       
 
            extra = total//10
            l3.append(total%10)
            
            if l1:
               l1=l1.next
            if l2:
               l2=l2.next
        f = ListNode(0)
        final = f
        for val in l3:
            final.next=ListNode(val)
            final = final.next
        return f.next  
