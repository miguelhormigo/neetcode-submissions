class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visit = set()

        def dfs(n, prev):
            if n in visit:
                return False
            
            visit.add(n)
            for neig in adj[n]:
                if neig == prev:
                    continue
                if not dfs(neig, n):
                    return False
            return True
        
        if not dfs(0, None):
            return False
        return len(visit) == n