from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        fresh = 0
        visited = set()
        row = len(grid)
        col = len(grid[0])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i,j))
                    visited.add((i,j))
                elif grid[i][j] == 1:
                    fresh += 1

        if fresh == 0:
            return 0

        minutes = 0    
        while q and fresh > 0:
            size = len(q)
            for _ in range(size):
                i,j = q.popleft()
                for ni,nj in [(i + 1,j),(i - 1,j),(i,j - 1),(i,j + 1)]:
                    if 0 <= ni < row and 0 <= nj < col and (ni,nj) not in visited:
                        if grid[ni][nj] == 1:
                            grid[ni][nj] = 2
                            visited.add((ni,nj))
                            q.append((ni,nj))
                            fresh -= 1
            minutes += 1

        if fresh > 0:
            return -1
        return minutes