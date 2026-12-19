class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        def dfs(node, parent):
            if node in visit:
                return False
            
            visit.add(node)
            for neig in adj[node]:
                if neig != parent and not dfs(neig, node):
                    return False
            return True

        adj = [[] for _ in range(1, len(edges) + 2)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

            visit = set()
            if not dfs(u, -1):
                return [u, v]