import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]

        for u,v,w in times:
            adj[u].append((v,w))

        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        pq = [(0,k)]
        while pq:
            d,node = heapq.heappop(pq)
            if d > dist[node]: continue

            for nei,weight in adj[node]:
                new_weight = d + weight

                if new_weight < dist[nei]:
                    dist[nei] = new_weight
                    heapq.heappush(pq,(new_weight,nei))
        
        ans = max(dist[1:])
        if ans == float('inf'):
            return -1
        return ans