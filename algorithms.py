import time
from queue import PriorityQueue

def h(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)


def reconstruct_path(came_from, current, draw):
    length = 0
    while current in came_from:
        current = came_from[current]
        current.make_path()
        length += 1
        draw()
    return length


def dijkstra(draw, grid, start, end):
    start_time = time.time()

    count = 0
    pq = PriorityQueue()
    pq.put((0, count, start))
    came_from = {}

    dist = {node: float("inf") for row in grid for node in row}
    dist[start] = 0

    pq_hash = {start}
    nodes_explored = 0

    while not pq.empty():
        current = pq.get()[2]
        pq_hash.remove(current)
        nodes_explored += 1

        if current == end:
            path_length = reconstruct_path(came_from, end, draw)
            end.make_end()
            end_time = time.time()

            return {
                "algorithm": "Dijkstra",
                "nodes_explored": nodes_explored,
                "path_length": path_length,
                "time_taken": end_time - start_time
            }

        for neighbor in current.neighbors:
            temp_dist = dist[current] + 1

            if temp_dist < dist[neighbor]:
                came_from[neighbor] = current
                dist[neighbor] = temp_dist
                if neighbor not in pq_hash:
                    count += 1
                    pq.put((dist[neighbor], count, neighbor))
                    pq_hash.add(neighbor)
                    neighbor.make_open()

        draw()
        if current != start:
            current.make_closed()

    return None


def astar(draw, grid, start, end):
    start_time = time.time()

    count = 0
    pq = PriorityQueue()
    pq.put((0, count, start))
    came_from = {}

    g_score = {node: float("inf") for row in grid for node in row}
    g_score[start] = 0

    f_score = {node: float("inf") for row in grid for node in row}
    f_score[start] = h(start.get_pos(), end.get_pos())

    pq_hash = {start}
    nodes_explored = 0

    while not pq.empty():
        current = pq.get()[2]
        pq_hash.remove(current)
        nodes_explored += 1

        if current == end:
            path_length = reconstruct_path(came_from, end, draw)
            end.make_end()
            end_time = time.time()

            return {
                "algorithm": "A*",
                "nodes_explored": nodes_explored,
                "path_length": path_length,
                "time_taken": end_time - start_time
            }

        for neighbor in current.neighbors:
            temp_g = g_score[current] + 1

            if temp_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g
                f_score[neighbor] = temp_g + h(neighbor.get_pos(), end.get_pos())

                if neighbor not in pq_hash:
                    count += 1
                    pq.put((f_score[neighbor], count, neighbor))
                    pq_hash.add(neighbor)
                    neighbor.make_open()

        draw()
        if current != start:
            current.make_closed()

    return None