from maze import Maze
from bfs import bfs

def main():
    maze = Maze()
    start = (0,0)
    end = (4, 4)
    print("Starting Maze:")
    maze.display()
    path = bfs(maze.grid, start, end)
    if path:
        print("\nPath found:")
        print(path)
        print("Number of moves:", len(path) - 1)
    else:
        print("\nNo path found.")

if __name__ == "__main__":
    main()