class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [set() for _ in range(numCourses)]
        for a, b in prerequisites:
            adj[a].add(b)
    
        def dfs(node, visited):
            if node in visited:
                return False
            if len(adj[node]) == 0:
                return True
            
            visited.add(node)
            for neig in adj[node]:
                if not dfs(neig, visited):
                    return False
            adj[node] = set()
            visited.remove(node)

            return True
        
        for n in range(numCourses):
            if not dfs(n, set()):
                return False
        return True