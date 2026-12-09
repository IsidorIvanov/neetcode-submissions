class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        stack = [root]
        pop = stack.pop
        push = stack.append
        while stack:
            node = pop()
            l, r = node.left, node.right
            node.left, node.right = r, l
            if l:
                push(l)
            if r:
                push(r)
        return root