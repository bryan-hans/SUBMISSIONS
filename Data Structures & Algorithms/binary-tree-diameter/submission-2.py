# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0 

        def dfs(curr):
            if not curr:
                return 0
            
            left_height = dfs(curr.left)
            right_height = dfs(curr.right)

            nonlocal res

            res = max(res, left_height + right_height)

            return max(left_height, right_height) + 1 
        dfs(root)
        return res

        