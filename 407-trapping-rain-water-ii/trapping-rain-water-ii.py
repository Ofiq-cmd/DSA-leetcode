class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:

        if not heightMap:
            return 0

        m = len(heightMap)
        n = len(heightMap[0])

        visited = [[False]*n for _ in range(m)]
        heap = []

        for r in range(m):
            for c in [0, n-1]:
                heapq.heappush(heap,(heightMap[r][c],r,c))
                visited[r][c]=True

        for c in range(n):
            for r in [0, m-1]:
                if not visited[r][c]:
                    heapq.heappush(heap,(heightMap[r][c],r,c))
                    visited[r][c]=True

        water = 0
        dirs = [(1,0),(-1,0),(0,1),(0,-1)]

        while heap:

            h,r,c = heapq.heappop(heap)

            for dr,dc in dirs:
                nr,nc = r+dr,c+dc

                if 0<=nr<m and 0<=nc<n and not visited[nr][nc]:

                    visited[nr][nc]=True

                    water += max(0,h-heightMap[nr][nc])

                    heapq.heappush(
                        heap,
                        (max(h,heightMap[nr][nc]),nr,nc)
                    )

        return water