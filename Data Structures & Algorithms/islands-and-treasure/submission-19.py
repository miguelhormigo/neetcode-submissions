class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF, m, n = 2147483647, len(grid), len(grid[0])

        q = deque()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    q.append((r, c))
        
        d = 0
        while q:
            new_q = deque()
            while q:
                r, c = q.popleft()
                if d == 0 and grid[r][c] == 0 or grid[r][c] == INF:
                    grid[r][c] = d
                    for i, j in ((1, 0), (0, 1), (0, -1), (-1, 0)):
                        ri, cj = r + i, c + j
                        if ri >= 0 and cj >= 0 and ri < m and cj < n and grid[ri][cj] == INF:
                            new_q.append((r + i, c + j))
            q = new_q
            d += 1