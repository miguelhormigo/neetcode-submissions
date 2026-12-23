# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preor = inor = 0

        def dfs(limit):
            nonlocal preor, inor
            
            if preor == len(preorder):
                return
            if inorder[inor] == limit:
                inor += 1
                return None
            
            root = TreeNode(preorder[preor])
            preor += 1
            root.left = dfs(root.val)
            root.right = dfs(limit)
            return root
        
        return dfs(float('inf'))