class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        res = 0

        memo = [[None] * n for _ in range(m)]

        def dfs(r, c):
            if r < 0 or c < 0 or r == m or c == n:
                return 0
            if r == (m - 1) and c == (n - 1):
                nonlocal res
                return 1
            if memo[r][c] != None:
                return memo[r][c]
            
            memo[r][c] = dfs(r, c + 1) + dfs(r + 1, c)
            return memo[r][c]
        
        return dfs(0, 0)