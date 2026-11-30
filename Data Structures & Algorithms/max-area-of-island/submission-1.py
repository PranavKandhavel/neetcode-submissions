class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        def dfs(i,j):
            area = 0
            if i < 0 or i >= row or j < 0 or j >= col:
                return 0
            
            if grid[i][j] == 0:
                return 0
            else: area += 1
            grid[i][j] = 0

            area += dfs(i - 1,j)
            area += dfs(i + 1,j)
            area += dfs(i,j - 1)
            area += dfs(i,j + 1)

            return area
        maxx = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    area = dfs(i,j)
                    maxx = max(maxx,area)
        return maxx