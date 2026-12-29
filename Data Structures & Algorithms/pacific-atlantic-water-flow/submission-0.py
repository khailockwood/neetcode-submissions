class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #start at every border block (block on outside ring)
        #run dfs from one ocean's blocks, only move on increasing or equal cells, every block that ocean touches: mark
        #run dfs from other ocean's blocks, only move on increasing or equal cells, every block that ocean touches: mark
        #use a set to track each oceans visited blocks, return duplicates in two sets

        pacSet = set()
        atlSet = set()

        ROWS = len(heights)
        COLS = len(heights[0])


        neighbors = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        def dfs(r, c, visited):
            visited.add((r, c))
            for row, col in neighbors:
                nr, nc = r + row, c + col
                if (nr, nc) in visited:
                    continue
                if nr >= len(heights) or nc >= len(heights[0]) or nr < 0 or nc < 0:
                    continue
                if heights[nr][nc] >= heights[r][c]:
                    visited.add((nr, nc))
                    dfs(nr, nc, visited)


        for cell in range(COLS):
            dfs(0, cell, pacSet)
        for cell in range(ROWS):
            dfs(cell, 0, pacSet)
        for cell in range(COLS):
            dfs(ROWS - 1, cell, atlSet)
        for cell in range(ROWS):
            dfs(cell, COLS - 1, atlSet)


        res = []
        for r, c in pacSet:
            if (r, c) in atlSet:
                res.append([r, c])
        return res

        



