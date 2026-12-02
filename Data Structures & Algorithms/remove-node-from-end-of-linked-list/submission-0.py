class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 1. reverse
        prev, curr = None, head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 2. remove the nth node from the START of the reversed list
        dummy = ListNode(0, prev)
        node = dummy
        for _ in range(n - 1):      # stop on the node BEFORE the target
            node = node.next
        node.next = node.next.next

        # 3. reverse back
        prev, curr = None, dummy.next
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev