class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid) - 1
        if grid[0][0] == 1 or grid[n][n] == 1:
            return -1

        visit = set()

        q = deque([[0, 0, 1]])
        while q:
            r, c, l = q.popleft()
            if r == c == n:
                return l
            
            for i, j in [[1,0],[0,1],[-1,0],[0,-1],[-1,-1],[-1,1],[1,1],[1,-1]]:
                ri, cj = r + i, c + j
                if 0 <= ri <= n and 0 <= cj <= n and grid[ri][cj] == 0 and (ri, cj) not in visit:
                    q.append([ri, cj, l + 1])
                    visit.add((ri, cj))
        
        return -1