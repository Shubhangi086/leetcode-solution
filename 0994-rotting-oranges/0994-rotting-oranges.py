class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        que = deque()
        fresh = 0
        time = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    que.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        if fresh == 0:
            return 0

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while que:
            size = len(que)

            for _ in range(size):
                i, j = que.popleft()

                for dx, dy in directions:
                    x = i + dx
                    y = j + dy

                    if (0 <= x < m and 0 <= y < n
                        and grid[x][y] == 1):
                        grid[x][y] = 2
                        que.append((x, y))
                        fresh -= 1

            time += 1

        return time - 1 if fresh == 0 else -1