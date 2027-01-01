class Solution:
    def numIslands(self, grid):
        if not grid:
            return 0

        n = len(grid)
        m = len(grid[0])
        count = 0

        def dfs(row, col):
            if (row < 0 or row >= n or
                col < 0 or col >= m or
                grid[row][col] != "1"):
                return

            grid[row][col] = "0"

            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr != 0 or dc != 0:
                        dfs(row + dr, col + dc)

        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)

        return count