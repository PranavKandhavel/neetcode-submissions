class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        def find(parent,x):
            if parent[x] != x:
                parent[x] = find(parent,parent[x])
            return parent[x]

        def union(parent,a,b):
            pa = find(parent,a)
            pb = find(parent,b)

            if pa == pb:
                return False
            parent[pb] = pa

            return True

        parent = list(range(len(edges) + 1))
        for u,v in edges:
            if(not union(parent,u,v)): return list((u,v))