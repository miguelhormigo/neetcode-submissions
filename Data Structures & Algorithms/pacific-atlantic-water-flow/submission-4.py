class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        R, C = len(heights), len(heights[0])
        pacific, atlantic = set(), set()

        def dfs(r, c, prevh, visit):
            key = (r, c)
            if r < 0 or c < 0 or r == R or c == C or key in visit or prevh > heights[r][c]:
                return
            
            visit.add(key)
            
            for i, j in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                dfs(r + i, c + j, heights[r][c], visit)
        
        for r in range(R):
            dfs(r, 0, -1, pacific)
        for c in range(C):
            dfs(0, c, -1, pacific)
        for r in range(R):
            dfs(r, C - 1, -1, atlantic)
        for c in range(C):
            dfs(R - 1, c, -1, atlantic)
        
        res = []
        for r in range(R):
            for c in range(C):
                key = (r, c)
                if key in pacific and key in atlantic:
                    res.append(list(key))
        return res