import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u,v,w in flights:
            adj[u].append((v,w))
        
        dist = [[float('inf')] *(k + 2) for _ in range(n)]
        dist[src][0] = 0
        pq = [(0,src,0)]

        while pq:
            d,node,fc = heapq.heappop(pq)

            if node == dst: return d

            if fc > k + 1: continue
            if d > dist[node][fc]: continue

            for nei,weight in adj[node]:
                new_weight = d + weight
                new_fc = fc + 1     
                if new_fc > k + 1: continue
                if new_weight < dist[nei][new_fc]:
                    dist[nei][new_fc] = new_weight
                    heapq.heappush(pq,(new_weight,nei,new_fc))
        return -1