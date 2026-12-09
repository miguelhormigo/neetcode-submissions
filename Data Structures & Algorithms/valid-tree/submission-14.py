class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visited = set()
        count = 0

        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)
            for neig in adj[node]:
                if neig == parent:
                    continue
                if not dfs(neig, node):
                    return False
            nonlocal count
            count += 1
            return True

        return dfs(0, -1) and count == n