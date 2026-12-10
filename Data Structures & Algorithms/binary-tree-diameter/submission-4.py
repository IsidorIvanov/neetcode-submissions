# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        _, d = self._helper(root) 
        return d 
    
    def _helper(self, root):
        if root is None:
            return 0, 0 # height, diameter 
        
        lh, ld = self._helper(root.left)
        rh, rd = self._helper(root.right) 
        h = 1 + max(lh, rh) 
        d = max(ld, rd, lh + rh) 
        return h, d 
        