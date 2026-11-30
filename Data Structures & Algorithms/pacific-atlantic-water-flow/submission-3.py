class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        at_set = set()
        pac_set = set()

        row = len(heights)
        col = len(heights[0])

        def dfs(r,c,visited):
            stack = [(r,c)]
            visited.add((r,c))

            while stack:
                i,j = stack.pop()

                for ni,nj in [(i + 1,j),(i - 1,j),(i,j - 1),(i,j + 1)]:
                    if 0 <= ni < row and 0 <= nj < col and (ni,nj) not in visited:
                        if heights[ni][nj] >= heights[i][j]:
                            stack.append((ni,nj))
                            visited.add((ni,nj))
        
        for i in range(col):
            dfs(0,i,pac_set)
            dfs(row - 1,i,at_set)

        for i in range(row):
            dfs(i,0,pac_set)
            dfs(i,col - 1,at_set)

        ans = []
        for i in range(row):
            for j in range(col):
                if (i,j) in at_set and (i,j) in pac_set:
                    ans.append((i,j))
        return ans