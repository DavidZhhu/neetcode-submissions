class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        from collections import deque
        q = deque()
        Area = 0

        def bfs(row,col):
            num = 1
            grid[row][col] = 0

            q.append((row, col))
            while q:
                r, c = q.popleft()
                for nr, nc in [(r, c-1), (r, c+1), (r-1, c), (r+1, c)]:
                    if 0<= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        q.append((nr, nc))
                        num += 1
                
            return num
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    Area = max(Area, bfs(r, c))
        
        return Area
