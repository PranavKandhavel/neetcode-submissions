
class Solution:
    def countComponents(self,n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        visited = set()
        st = [0]
        count = 0

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        for i in range(n):
            if i not in visited:
                count += 1
                st = [i]
            while st:
                    node = st.pop()
                    visited.add(node)

                    for nei in graph[node]:
                        if nei not in visited:
                            st.append(nei)
                
        return count
