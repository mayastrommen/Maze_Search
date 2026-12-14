from collections import deque

def bfs(maze, start, end):
    queue = deque([(start, [start])])
    visited = {start}
    explored = 0
    directions = [(-1, 0),
                  (1, 0),
                  (0, -1),
                  (0,1)]
    while queue:
        current, path = queue.popleft()
        explored += 1
        if current == end:
            return path, explored
        for dr, dc in directions:
            new_row = current[0] + dr
            new_col = current[1] + dc
            if (0 <= new_row < len(maze) and
                    0 <= new_col < len(maze[0])):
                if (maze[new_row][new_col] != 1 and
                        (new_row, new_col) not in visited):
                    visited.add((new_row, new_col))
                    new_path = path + [(new_row, new_col)]
                    queue.append(((new_row, new_col), new_path))
    return None, explored

def dfs(maze, start, end):
    stack = [(start, [start])]
    visited = {start}
    explored = 0
    directions = [(-1, 0),
                  (1, 0),
                  (0, -1),
                  (0,1)]
    while stack:
        current, path = stack.pop()
        explored += 1
        if current == end:
            return path, explored
        for dr, dc in directions:
            new_row = current[0] + dr
            new_col = current[1] + dc
            if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0])):
                if (maze[new_row][new_col] != 1 and
                        (new_row, new_col) not in visited):
                    visited.add((new_row, new_col))
                    new_path = path + [(new_row, new_col)]
                    stack.append(((new_row, new_col), new_path))
    return None, explored