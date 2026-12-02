class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new = {None: None}

        # Pass 1: create a brand-new node for every old node
        curr = head
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next

        # Pass 2: link the new nodes to each other
        curr = head
        while curr:
            copy = old_to_new[curr]
            copy.next = old_to_new[curr.next]       # the copy of the next node
            copy.random = old_to_new[curr.random]   # the copy of the random node
            curr = curr.next

        return old_to_new[head]                     # the copy of the first node