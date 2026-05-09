from typing import Optional

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        pass


if __name__ == "__main__":
    solution = Solution()
    print(solution.detectCycle(ListNode(3,ListNode(2,ListNode(0,ListNode(-4))))))    
