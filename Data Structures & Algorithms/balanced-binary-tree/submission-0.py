# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def visina(node):
            if node is None:
                return 0
            levo = visina(node.left)
            desno = visina(node.right)
            if levo == -1:
                return -1
            if desno == -1:
                return -1
            raz = abs(levo - desno)
            if raz > 1:
                return -1
            return 1 + max(levo,desno)
        if visina(root) == -1:
            return False
        else:
            return True