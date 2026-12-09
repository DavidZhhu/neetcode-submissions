class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        from collections import deque
        q = deque()
        visited = set()
        Area = 0

        def bfs(row,col):
            num = 1
            q.append((row, col))
            visited.add((row,col))
            while q:
                r, c = q.popleft()
                for nr, nc in [(r, c-1), (r, c+1), (r-1, c), (r+1, c)]:
                    if 0<= nr < len(grid) and 0 <= nc < len(grid[0]) and (nr, nc) not in visited and grid[nr][nc] == 1:
                        visited.add((nr, nc))
                        q.append((nr, nc))
                        num += 1
                
            return num
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r, c) not in visited and grid[r][c] == 1:
                    q.append((r, c))
                    Area = max(Area, bfs(r, c))
        
        return Area
