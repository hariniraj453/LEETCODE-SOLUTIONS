import heapq

class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        m, n = len(heightMap), len(heightMap[0])
        vis = [[0]*n for _ in range(m)]
        h = []
        
        for i in range(m):
            for j in range(n):
                if i in (0, m-1) or j in (0, n-1):
                    heapq.heappush(h, (heightMap[i][j], i, j))
                    vis[i][j] = 1
        
        ans = 0
        while h:
            height, x, y = heapq.heappop(h)
            for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                nx, ny = x+dx, y+dy
                if 0 <= nx < m and 0 <= ny < n and not vis[nx][ny]:
                    vis[nx][ny] = 1
                    ans += max(0, height - heightMap[nx][ny])
                    heapq.heappush(h, (max(height, heightMap[nx][ny]), nx, ny))
        return ans