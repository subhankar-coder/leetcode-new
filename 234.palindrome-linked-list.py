from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        tail = head
        def isPalindromeHelper(tail):
            nonlocal head
            if not tail:
                return True                       
            if isPalindromeHelper(tail.next) and head.val == tail.val:
                head = head.next
                return True
        return False
        return isPalindromeHelper(tail)
if __name__ == "__main__":
    solution = Solution()
    print(solution.isPalindrome(ListNode(1,ListNode(2))) )   
    
