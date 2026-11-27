class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ans = []
        row = len(heights)
        col = len(heights[0])
        visited_pacific = set()
        visited_atlantic = set()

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


        for r in range(row):
            dfs(r,0,visited_pacific)
            dfs(r,col - 1,visited_atlantic)

        for c in range(col):
            dfs(0,c,visited_pacific)
            dfs(row - 1,c,visited_atlantic)
            
        for r in range(row):
            for c in range(col):
                if (r,c) in visited_pacific and (r,c) in visited_atlantic:
                    ans.append((r,c))

        return ans