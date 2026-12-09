class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            adj[a].append(b)
        
        visited = set()
        in_sol = set()
        res = []

        def dfs(node):
            if node in visited:
                return False
            if len(adj[node]) == 0:
                if node not in in_sol:
                    in_sol.add(node)
                    res.append(node)
                return True
            
            visited.add(node)
            for neig in adj[node]:
                if not dfs(neig):
                    return False
            visited.remove(node)
            adj[node] = []
            if node not in in_sol:
                in_sol.add(node)
                res.append(node)
            return True
        
        for node in range(numCourses):
            if not dfs(node):
                return []
        return res