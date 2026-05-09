from heapq import heappush, heappop

class Node:
    def __init__(self, d,next=None,bottom=None):
        self.data=d
        self.next=next
        self.bottom=bottom


class Solution:
    def merge(self,ll1,ll2):
        head = root= Node(-1)
        while ll1 or ll2:
            if not ll2 or (ll1 and ll1.data < ll2.data):
                head.bottom = ll1
                ll1=ll1.bottom
            else:
                head.bottom = ll2
                ll2 = ll2.bottom
            head = head.bottom
        return root.bottom

    def flatten(self, root):
        # if not root or not root.next:
        #    return root
        # root.next = self.flatten(root.next)
        # head = self.merge(root,root.next)
        # return head
        pq=[]
        head = tail=None
        while root:
          heappush(pq,(root.data,root))
          root = root.next

        while pq:
            _,min_node = heappop(pq)
            if not head:
                head = min_node
                tail = min_node
            else:
                tail.bottom = min_node
                tail = tail.bottom
            if min_node.bottom:
                heappush(pq,(min_node.bottom.data,min_node.bottom))
                
        return head




if __name__ == "__main__":
    solution = Solution()
    fourth=Node(28,None,Node(40,None,Node(45,None,None)))
    third = Node(19,fourth,Node(22,None,None))
    second = Node(10,third,Node(20,None,None))
    head = Node(5,second,Node(7,None,Node(8,None,None)))
    res = solution.flatten(head)
    while res:
        print(res.data)
        res = res.bottom