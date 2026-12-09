class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            adj[a].append(b)
    
        visited = set()
    
        def dfs(node):
            if node in visited:
                return False
            if len(adj[node]) == 0:
                return True
            
            visited.add(node)
            for neig in adj[node]:
                if not dfs(neig):
                    return False
            adj[node] = []
            visited.remove(node)

            return True
        
        for n in range(numCourses):
            if not dfs(n):
                return False
        return True