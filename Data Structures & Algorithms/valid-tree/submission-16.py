class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visit = set()

        def dfs(node, parent):
            if node in visit:
                return False
            
            visit.add(node)
            for neig in adj[node]:
                if neig != parent and not dfs(neig, node):
                    return False
            
            return True
        
        return dfs(0, -1) and len(visit) == n