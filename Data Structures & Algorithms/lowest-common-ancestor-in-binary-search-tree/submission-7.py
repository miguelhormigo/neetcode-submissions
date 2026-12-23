# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(node):
            if not node:
                return 0, node

            res = 0
            if node.val == p.val:
                res = 1
            elif node.val == q.val:
                res = 2
            
            lres, n = dfs(node.left)
            if lres == 3:
                return 3, n
            rres, n = dfs(node.right)
            if rres == 3:
                return 3, n

            return res | lres | rres, node
        
        val, res = dfs(root)
        return res
            