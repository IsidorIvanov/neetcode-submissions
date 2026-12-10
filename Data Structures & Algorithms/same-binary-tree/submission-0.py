# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        arr = [p]
        temp = [q]
        while arr:
            curr1 = arr.pop()
            curr2 = temp.pop()
            if not curr1 and not curr2:
                continue
            
            if not curr1 or not curr2:
                return False
            
            if curr1.val != curr2.val:
                return False
            arr.append(curr1.left)
            arr.append(curr1.right)
            temp.append(curr2.left)
            temp.append(curr2.right)
        return True
            


