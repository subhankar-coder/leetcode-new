# Definition for singly-linked list.
from typing import Optional
class ListNode:
 def __init__(self, val=0, next=None):
     self.val = val
     self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        root,count = head,0
        while root:
            count+=1
            root = root.next
        mod = k % count
        root = head
        # print(mod,count,k)
        def rotateHelper(root_node):
            nonlocal root,mod
            if root_node and not root_node.next:
                return 
            
            rotateHelper(root_node.next)
            # print("root_node",root_node.val,root_node.next.val)
            if mod > 0:
                # print(root.val,root_node.val)
                root_node.next.next = root
                root = root_node.next
                root_node.next = None
            mod-=1
                
        rotateHelper(head)
        return root
        

if __name__ == "__main__":
    solution = Solution()
    head = solution.rotateRight(ListNode(1,ListNode(2,ListNode(3,ListNode(4,ListNode(5))))),2)
    while head:
        print(head.val)
        head = head.next
"""
    1 -> 2 -> 3 -> 4 -> 5
    
    mod = 2 % 5 = 2
    
    head.next and not head.next.next
    head = 4 , head.next = 5, head.next.next = none
    head.next.next = root,
    root = head.next
    head.next = None

"""
