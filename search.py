from collections import deque

def bfs(maze, start, end):
    """Finds shortest path through maze using BFS algo"""

    # Initializes queue and sets starting values
    queue = deque([(start, [start])])
    visited = {start}
    explored = 0
    directions = [(-1, 0),
                  (1, 0),
                  (0, -1),
                  (0,1)]

    # continues searching until queue empty or path found
    while queue:

        # Remove first pos. from queue
        current, path = queue.popleft()
        explored += 1

        # Check if end reached
        if current == end:
            return path, explored

        # Checks neighbor cells
        for dr, dc in directions:

            # Sets new pos.
            new_row = current[0] + dr
            new_col = current[1] + dc

            # Make sure new pos. in maze
            if (0 <= new_row < len(maze) and
                    0 <= new_col < len(maze[0])):

                # Check to make sure not wall, or already vististed
                if (maze[new_row][new_col] != 1 and
                        (new_row, new_col) not in visited):

                    # Mark as visited
                    visited.add((new_row, new_col))

                    # Add new position to current path and add this to queue
                    new_path = path + [(new_row, new_col)]
                    queue.append(((new_row, new_col), new_path))
    return None, explored

def dfs(maze, start, end):
    """Finds shortest path through maze using DFS"""

    # Initializes stack and starting values
    stack = [(start, [start])]
    visited = {start}
    explored = 0
    directions = [(-1, 0),
                  (1, 0),
                  (0, -1),
                  (0,1)]


    # Searches while positions still in stack
    while stack:

        # Remove most recently added pos.
        current, path = stack.pop()
        explored += 1

        # Check if end reached
        if current == end:
            return path, explored

        # Check neighbor cells
        for dr, dc in directions:

            # Sets new pos.
            new_row = current[0] + dr
            new_col = current[1] + dc

            # Make sure new pos. in maze
            if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0])):

                # Make sure new pos. not wall or already visited
                if (maze[new_row][new_col] != 1 and
                        (new_row, new_col) not in visited):

                    # Mark new pos. as visited
                    visited.add((new_row, new_col))

                    # Add new pos. to path, and these to stack
                    new_path = path + [(new_row, new_col)]
                    stack.append(((new_row, new_col), new_path))
    return None, explored