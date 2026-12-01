class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        def get_size(node):
            size = 0
            while node:
                size += 1
                node = node.next
            return size

        size = get_size(head)
        self.curr = head

        def build(left, right):
            if left > right:
                return None

            mid = (left + right) // 2

            left_subtree = build(left, mid - 1)

            root = TreeNode(self.curr.val)
            root.left = left_subtree

            self.curr = self.curr.next

            root.right = build(mid + 1, right)

            return root

        return build(0, size - 1)