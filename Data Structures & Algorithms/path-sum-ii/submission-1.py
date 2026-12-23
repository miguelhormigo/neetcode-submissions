# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        res = []

        def dfs(node, path, cursum):
            if not node:
                return
            if not node.left and not node.right:
                if cursum + node.val == targetSum:
                    path.append(node.val)
                    res.append(path.copy())
                    path.pop()
                else:
                    return
            
            path.append(node.val)
            cursum += node.val
            if node.left:
                dfs(node.left, path, cursum)
            if node.right:
                dfs(node.right, path, cursum)
            path.pop()
            cursum -= node.val
        
        dfs(root, [], 0)
        return res