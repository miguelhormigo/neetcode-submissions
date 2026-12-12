class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((w, v))
        
        t = 0
        visit = set()
        min_heap = [(0, k)]
        while min_heap:
            t, node = heapq.heappop(min_heap)
            if node in visit:
                continue
            visit.add(node)
            for neig_w, neig in adj[node]:
                if neig not in visit:
                    heapq.heappush(min_heap, (t + neig_w, neig))
            if len(visit) == n:
                return t
        return -1