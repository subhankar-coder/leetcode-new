from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # print(head.val)
        if head == None:
            return None
        temp_head = head
        for _ in range(k):
            if not temp_head:
                return head
            temp_head = temp_head.next
        def reverseNode():
            print("in reverse node")
            last_head,curr_head = None,head
            for _ in range(k):
                if curr_head:
                    tmp_next=curr_head.next
                    curr_head.next = last_head
                    last_head = curr_head
                    curr_head = tmp_next
             
            return last_head,curr_head
        last_head,curr_head= reverseNode()
        # print(last_head.val,curr_head.val)
        head.next = self.reverseKGroup(curr_head,k)
        return last_head

if __name__ == "__main__":
    solution = Solution()
    head = solution.reverseKGroup(ListNode(1,ListNode(2,ListNode(3,ListNode(4,ListNode(5))))),2)
    while head:
        print(head.val)
        head = head.next

"""

 1 -> 2 -> 3 -> 4 -> 5
 

""" 
