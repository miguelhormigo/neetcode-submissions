class Solution:
    def solve(self, board: List[List[str]]) -> None:
        M, N = len(board), len(board[0])

        visit = set()
        def dfs(r, c):
            key = (r, c)
            if r < 0 or c < 0 or r == M or c == N or board[r][c] == 'X' or key in visit:
                return
            
            board[r][c] = 'T'
            visit.add(key)

            for i, j in [[1, 0], [0, 1], [0, -1], [-1, 0]]:
                dfs(r + i, c + j)
        
        pass
    
        for r in range(M):
            dfs(r, 0)
            dfs(r, N - 1)
        for c in range(N):
            dfs(0, c)
            dfs(M - 1, c)
        
        for r in range(M):
            for c in range(N):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'