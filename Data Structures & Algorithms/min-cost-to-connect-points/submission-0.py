class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        def manhattan(points):
            n = len(points)
            edges = []
            for i in range(n):
                x1 = points[i][0]
                y1 = points[i][1]
                for j in range (i + 1,n):
                    x2 = points[j][0]
                    y2 = points[j][1]

                    dist = abs(x1 - x2) + abs(y1 - y2)
                    edges.append((i,j,dist))
            return edges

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

        def kruskals(n,edges):
            edges.sort(key = lambda x:x[2])
            parent = list(range(n))

            total = count = 0
            for u,v,w in edges:
                if union(parent,u,v):
                    total += w
                    count += 1

                if count == n - 1:
                    break
            if count != n - 1: return -1

            return total

        n = len(points)
        return kruskals(n,manhattan(points))
