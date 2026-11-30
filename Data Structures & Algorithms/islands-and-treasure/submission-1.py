from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited = set()
        q = deque()
        row = len(grid)
        col = len(grid[0])

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 0:
                    q.append((i,j))
        
        while q:
            i,j = q.popleft()
            visited.add((i,j))

            for ni,nj in [(i + 1,j),(i - 1,j),(i,j + 1),(i,j - 1)]:
                if 0 <= ni < row and 0 <= nj < col:
                    if grid[ni][nj] == 2147483647:
                        grid[ni][nj] = grid[i][j] + 1
                        visited.add((ni,nj))
                        q.append((ni,nj))