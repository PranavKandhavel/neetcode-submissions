from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        q = deque([])
        visited = set()
        row = len(board)
        col = len(board[0])
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O' and (i == 0 or i == row - 1 or j == 0 or j == col - 1):
                    q.append((i,j))
                    visited.add((i,j))

        while q:
            i,j = q.popleft()

            for ni,nj in [(i + 1,j),(i - 1,j),(i,j - 1),(i,j + 1)]:
                if 0 <= ni < row and 0 <= nj < col and (ni,nj) not in visited:
                    if board[ni][nj] == 'O':
                        visited.add((ni,nj))
                        q.append((ni,nj))
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O' and (i,j) not in visited:
                    board[i][j] = 'X'

        