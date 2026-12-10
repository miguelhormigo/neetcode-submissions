class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(len(edges) + 1)]

        def dfs(a, b, visit):
            if adj[a] == []:
                return False
            
            visit.add(a)

            for neig in adj[a]:
                if neig in visit:
                    continue
                if neig == b or dfs(neig, b, visit):
                    return True
            return False
        
        for a, b in edges:
            if not dfs(a, b, set()):
                adj[a].append(b)
                adj[b].append(a)
            else:
                return [a, b]