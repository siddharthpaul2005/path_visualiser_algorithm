import pygame
from grid import make_grid, draw_grid
from algorithms import dijkstra, astar
from maze import generate_maze

pygame.init()
pygame.font.init()

WIDTH = 600
ROWS = 31
PANEL_HEIGHT = 80

WIN = pygame.display.set_mode((WIDTH, WIDTH + PANEL_HEIGHT))
pygame.display.set_caption("Pathfinding Visualizer")


def get_clicked_pos(pos, rows, width):
    gap = width // rows
    x, y = pos

    if y < PANEL_HEIGHT:
        return None, None

    row = (y - PANEL_HEIGHT) // gap
    col = x // gap


    return row, col


def draw(win, grid, rows, width, result=None):
    win.fill((255, 255, 255))

    # Draw panel background
    pygame.draw.rect(win, (230, 230, 230), (0, 0, width, PANEL_HEIGHT))

    # Draw stats text
    if result:
        font = pygame.font.SysFont("arial", 18)

        text1 = font.render(f"Algorithm: {result['algorithm']}", True, (0, 0, 0))
        text2 = font.render(f"Nodes Explored: {result['nodes_explored']}", True, (0, 0, 0))
        text3 = font.render(f"Path Length: {result['path_length']}", True, (0, 0, 0))
        text4 = font.render(f"Time: {result['time_taken']:.5f} sec", True, (0, 0, 0))

        win.blit(text1, (10, 10))
        win.blit(text2, (10, 30))
        win.blit(text3, (300, 10))
        win.blit(text4, (300, 30))

    # Draw grid below panel
    for row in grid:
        for node in row:
            node.draw(win)

    draw_grid(win, rows, width)

    pygame.display.update()

def main():
    grid = make_grid(ROWS, WIDTH)
    font = pygame.font.SysFont("arial", 18)
    result = None
    start = None
    end = None
    run = True
    while run:
        draw(WIN, grid, ROWS, WIDTH, result)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # LEFT CLICK
            if pygame.mouse.get_pressed()[0]:
                pos = pygame.mouse.get_pos()
                row, col = get_clicked_pos(pos, ROWS, WIDTH)
                
                if row is not None and col is not None:
                    node = grid[row][col]

                    if not start and node != end:
                        start = node
                        start.make_start()

                    elif not end and node != start:
                        end = node
                        end.make_end()

                    elif node != end and node != start:
                        node.make_barrier()

            # RIGHT CLICK
            if pygame.mouse.get_pressed()[2]:
                pos = pygame.mouse.get_pos()
                row, col = get_clicked_pos(pos, ROWS, WIDTH)
                
                if row is not None and col is not None:
                    node = grid[row][col]
                    node.reset()

                    if node == start:
                        start = None
                    elif node == end:
                        end = None

            # KEYBOARD CONTROLS
            if event.type == pygame.KEYDOWN:

                # Run Dijkstra
                if event.key == pygame.K_d and start and end:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)

                    result = dijkstra(lambda: draw(WIN, grid, ROWS, WIDTH), grid, start, end)

                    if result:
                        print(result)

                # Run A*
                if event.key == pygame.K_a and start and end:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)

                    result = astar(lambda: draw(WIN, grid, ROWS, WIDTH), grid, start, end)

                    if result:
                        print(result)

                # Clear grid
                if event.key == pygame.K_c:
                    start = None
                    end = None
                    grid = make_grid(ROWS, WIDTH)

                # Generate Maze
                if event.key == pygame.K_m:
                    start = None
                    end = None
                    generate_maze(grid, ROWS)

                    start = grid[0][0]
                    end = grid[ROWS - 1][ROWS - 1]

                    start.make_start()
                    end.make_end()

    pygame.quit()


if __name__ == "__main__":
    main()