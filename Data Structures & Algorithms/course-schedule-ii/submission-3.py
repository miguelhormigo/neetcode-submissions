class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        for c, pre in prerequisites:
            adj[c].append(pre)
        
        res, in_res = [], set()
        visit = set()
        def dfs(c):
            if c in visit:
                return False
            if adj[c] == []:
                if c not in in_res:
                    in_res.add(c)
                    res.append(c)
                return True
            
            visit.add(c)
            for pre in adj[c]:
                if not dfs(pre):
                    return False
            visit.remove(c)
            if c not in in_res:
                in_res.add(c)
                res.append(c)
            adj[c] = []
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return []
        return res