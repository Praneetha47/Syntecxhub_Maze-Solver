from collections import deque

def bfs(maze, start, goal):
    rows, cols = len(maze), len(maze[0])

    queue = deque([start])
    visited = [start]
    came_from = {}

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1], visited

        x, y = current

        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy
            neighbor = (nx, ny)

            if 0 <= nx < rows and 0 <= ny < cols:
                if maze[nx][ny] == "#":
                    continue

                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.append(neighbor)
                    came_from[neighbor] = current

    return None, visited