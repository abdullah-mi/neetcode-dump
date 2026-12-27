class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # base case: empty grid
        if grid == [] or not grid:
            return 0

        island_count = 0
        rows = len(grid)
        cols = len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    island_count += 1

                    island = [(r,c)]
                    grid[r][c] = "0"

                    while island:
                        row, col = island.pop()

                        for ir, ic in (
                            (row - 1, col),
                            (row + 1, col),
                            (row, col -1),
                            (row, col + 1),
                        ):
                            if (
                                0 <= ir < rows and
                                0 <= ic < cols and
                                grid[ir][ic] == "1"
                            ):
                                grid[ir][ic] = "0"
                                island.append((ir, ic))

        return island_count