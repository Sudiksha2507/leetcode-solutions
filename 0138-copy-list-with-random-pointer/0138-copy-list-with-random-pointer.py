class Solution:
    def copyRandomList(self, head):
        old_to_new = {}

        curr = head

        # Create copies of all nodes
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next

        curr = head

        # Connect next and random pointers
        while curr:
            old_to_new[curr].next = old_to_new.get(curr.next)
            old_to_new[curr].random = old_to_new.get(curr.random)
            curr = curr.next

        return old_to_new.get(head)