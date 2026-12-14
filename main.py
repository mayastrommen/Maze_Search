from maze import Maze
from bfs import bfs

def display_solution(self, path):
    if path is None:
        print("No solution found.")
        return
    for row, col in path:
        if self.grid[row][col] not in ['S', 'E']:
            self.grid[row][col] = '+'
    self.display()
def main():
    maze = Maze()
    start = (0,0)
    end = (4, 4)
    print("Starting Maze:")
    maze.display()
    path = bfs(maze.grid, start, end)
    maze.display_solution(path)

if __name__ == "__main__":
    main()