class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u, v, w in times:
            adj[u].append((v, w))
        
        min_heap = []
        for v, w in adj[k]:
            heapq.heappush(min_heap, (w, v))
        
        visit = set([k])
        while min_heap:
            time, u = heapq.heappop(min_heap)

            # print(u, time)

            if u in visit:
                continue

            visit.add(u)

            if len(visit) == n:
                return time

            for neig, neig_w in adj[u]:
                if neig not in visit:
                    heapq.heappush(min_heap, (neig_w + time, neig))
        
        return time if len(visit) == n else -1