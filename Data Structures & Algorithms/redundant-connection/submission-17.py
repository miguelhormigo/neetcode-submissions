class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(len(edges) + 1)]
        degree = [0] * (len(edges) + 1)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            degree[u] += 1
            degree[v] += 1
        
        q = deque()
        for n, d in enumerate(degree):
            if d == 1:
                q.append(n)
        
        print(degree)
        while q:
            n = q.popleft()
            for neig in adj[n]:
                degree[n] -= 1
                degree[neig] -= 1
                if degree[neig] == 1:
                    q.append(neig)
        
        for u, v in reversed(edges):
            if degree[u] == degree[v] == 2:
                return [u, v]
        return []