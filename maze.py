class Maze:
    def __init__(self):
        """Initializes maze in 2D grid, 5x5"""

        # 0 for open, 1 for wall, S for start, E for end
        self.grid = [['S', 0, 1, 0, 0],
                     [1, 0, 1, 0, 1],
                     [0, 0, 0, 0, 1],
                     [0, 1, 1, 0, 0],
                     [0, 0, 0, 0, 'E']]

        # Number of rows and columns
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

    def display_solution(self, path):
        """Display solved maze, path shown"""

        # Make sure solution found
        if path is None:
            print("No solution found.")
            return

        # Create copy of maze, leave original the same
        solved_maze = [row.copy() for row in self.grid]

        # Mark pos in solved maze
        for row, col in path:

            # Keep start and end same in path
            if solved_maze[row][col] not in ['S', 'E']:
                solved_maze[row][col] = '+'

        # Print solved maze
        print("\nSolved Maze:")
        for row in solved_maze:
            print(" ".join(str(cell) for cell in row))

    def display(self):
        """Display original maze"""
        for row in self.grid:
            print(" ".join(str(cell) for cell in row))