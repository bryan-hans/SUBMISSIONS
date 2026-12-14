# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, maxF):
            if not root:
                return 0 
            
            res = 1 if root.val >= maxF else 0 
            maxF = max(maxF, root.val)

            res += dfs(root.left, maxF)
            res += dfs(root.right, maxF)

            return res
        return dfs(root, root.val)
        
    