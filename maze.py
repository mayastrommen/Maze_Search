class Maze:
    def __init__(self):
        self.grid = [['S', 0, 1, 0, 0],
                     [1, 0, 1, 0, 1],
                     [0, 0, 0, 0, 1],
                     [0, 1, 1, 0, 0],
                     [0, 0, 0, 0, 'E']]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

    def display(self):
        for row in self.grid:
            print(" ".join(str(cell) for cell in row))