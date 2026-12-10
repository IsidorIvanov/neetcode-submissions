# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0
        if root is None:
            return 0
        def visina(node):
            if node is None: return 0
            levo = visina(node.left)
            desno = visina(node.right)
            self.diameter = max(self.diameter,levo + desno)
            return  1 + max(levo,desno)
        visina(root)
        return self.diameter