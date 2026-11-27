
class Solution:
    def validTree(self,n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False

        graph = [[] for _ in range(n)]
        visited = set()

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs(node):
            visited.add(node)

            for nei in graph[node]:
                if nei not in visited:
                    dfs(nei)

        dfs(0)

        return len(visited) == n
