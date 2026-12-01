class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visit = set()
        def dfs(node, prev):
            if node in visit:
                return
            
            visit.add(node)

            for neig in adj[node]:
                dfs(neig, node)
        
        count = 0
        for node in range(n):
            if node not in visit:
                count += 1
                dfs(node, -1)
        return count