class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        count = 0
        visit = set()

        def dfs(node, parent):
            if node in visit:
                return
            
            visit.add(node)
            for neig in adj[node]:
                if neig == parent:
                    continue
                dfs(neig, node)
            
            return True
        
        for node in range(n):
            if node not in visit:
                count += 1
                dfs(node, -1)
        return count