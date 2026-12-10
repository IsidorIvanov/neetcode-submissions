# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_precnik = 0
        if root is None:
            return 0
        def visina(node):
            if node is None: return 0
            depth = 0
            curr = [node]
            while curr:
                depth+=1
                same_level = []
                for node in curr:
                    if node.left is not None:
                        same_level.append(node.left)
                    if node.right is not None:
                        same_level.append(node.right)
                curr=same_level
            return depth
        arr = [root]
        max_path=[]
        while arr:
            curr = arr.pop()
            max_path.append(visina(curr.left)+visina(curr.right))
            if curr.right is not None:
                arr.append(curr.right)
            if curr.left is not None:
                arr.append(curr.left)
        return max(max_path)
