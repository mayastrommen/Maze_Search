from maze import Maze
from bfs import bfs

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