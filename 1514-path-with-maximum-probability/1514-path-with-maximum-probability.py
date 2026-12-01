import heapq

class Solution:
    def maxProbability(self, n, edges, succProb, start, end):
        graph = [[] for _ in range(n)]
        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))

        prob = [0] * n
        prob[start] = 1
        heap = [(-1, start)]  # max heap

        while heap:
            curr, node = heapq.heappop(heap)
            curr = -curr
            if node == end:
                return curr
            for nei, p in graph[node]:
                new = curr * p
                if new > prob[nei]:
                    prob[nei] = new
                    heapq.heappush(heap, (-new, nei))
        return 0