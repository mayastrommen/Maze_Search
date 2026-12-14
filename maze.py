class Maze:
    def __init__(self):
        self.grid = [['S', 0, 1, 0, 0],
                     [1, 0, 1, 0, 1],
                     [0, 0, 0, 0, 1],
                     [0, 1, 1, 0, 0],
                     [0, 0, 0, 0, 'E']]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

    def display_solution(self, path):
        if path is None:
            print("No solution found.")
            return
        solved_maze = [row.copy() for row in self.grid]
        for row, col in path:
            if solved_maze[row][col] not in ['S', 'E']:
                solved_maze[row][col] = '+'
        print("\nSolved Maze:")
        for row in solved_maze:
            print(" ".join(str(cell) for cell in row))

    def display(self):
        for row in self.grid:
            print(" ".join(str(cell) for cell in row))