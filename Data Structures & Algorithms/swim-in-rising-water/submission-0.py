class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        row = len(grid)
        col = len(grid[0])

        def dfs(k):

            if len(grid) == 1:
                if grid[0][0] <= k:
                    return True
                return False
            if grid[0][0] > k: return False
            visited = {(0,0)}
            st = [(0,0)]
            while st:
                i,j = st.pop()
                
                for ni,nj in [(i + 1,j),(i - 1,j),(i,j - 1),(i,j + 1)]:
                    if 0 <= ni < row and 0 <= nj < col:
                        if grid[ni][nj] <= k and (ni,nj) not in visited:
                            st.append((ni,nj))
                            visited.add((ni,nj))
                            if ni == n - 1 and nj == n - 1:
                                return True
            return False
                    

        def bs():
            low = 0
            high = float('-inf')
            for i in range(len(grid)):
                for j in range(len(grid[0])):
                    high = max(grid[i][j],high)
            
            while low <= high:
                mid = (high + low) // 2
                if dfs(mid):
                    high = mid - 1
                else:
                    low = mid + 1
            return low
        
        return bs()
