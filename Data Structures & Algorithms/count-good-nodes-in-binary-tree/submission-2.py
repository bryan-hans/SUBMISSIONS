# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxF):
            if not node:
                return 0
            res = 1 if node.val >= maxF else 0 
            maxF = max(maxF, node.val)

            res += dfs(node.left, maxF)
            res += dfs(node.right, maxF)

            return res
        return dfs(root, root.val)
        