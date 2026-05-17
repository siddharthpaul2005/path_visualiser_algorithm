import random

def generate_maze(grid, rows):
    # First make everything a wall
    for row in grid:
        for node in row:
            node.make_barrier()

    def carve_path(r, c):
        grid[r][c].reset()

        directions = [(2, 0), (-2, 0), (0, 2), (0, -2)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < rows:
                if grid[nr][nc].is_barrier():
                    grid[r + dr // 2][c + dc // 2].reset()
                    carve_path(nr, nc)

    carve_path(0, 0)