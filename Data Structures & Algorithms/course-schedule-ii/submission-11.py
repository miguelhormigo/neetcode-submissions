class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        blockers = [0] * n
        reqs = [[] for _ in range(n)]
        for u, v in prerequisites:
            reqs[v].append(u)
            blockers[u] += 1
        
        res = []
        q = deque()
        for c in range(n):
            if blockers[c] == 0:
                q.append(c)

        while q:
            c = q.popleft()
            res.append(c)
            for neig in reqs[c]:
                blockers[neig] -= 1
                if blockers[neig] == 0:
                    q.append(neig)
        return res if len(res) == n else []