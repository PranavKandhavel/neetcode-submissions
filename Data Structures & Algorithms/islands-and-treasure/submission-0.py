from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque([])
        visited = set()
        row = len(grid)
        col = len(grid[0])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append((i,j))
                    visited.add((i,j))

        while q:
            i,j = q.popleft()
            for ni,nj in [(i + 1,j),(i,j + 1),(i - 1,j),(i,j - 1)]:
                if 0 <= ni < row and 0 <= nj < col and (ni,nj) not in visited:
                    if grid[ni][nj] != -1 and grid[ni][nj] != 0:
                        grid[ni][nj] = grid[i][j] + 1
                        q.append((ni,nj))
                        visited.add((ni,nj))