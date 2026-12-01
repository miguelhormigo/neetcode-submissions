class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        visit = [False] * n
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        def dfs(node):
            visit[node] = True
            for neig in adj[node]:
                if not visit[neig]:
                    dfs(neig)
        
        count = 0
        for node in range(n):
            if not visit[node]:
                count += 1
                dfs(node)
        return count