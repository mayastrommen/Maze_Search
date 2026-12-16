from maze import Maze
from search import bfs
from search import dfs

def main():

    # Creates maze
    maze = Maze()
    start = (0,0)
    end = (4, 4)

    # Starts and shows original maze
    print("Maze Solver!\n")
    print("Starting Maze:\n")
    maze.display()

    # Allow user to pick algo(1 - BFS, 2 - DFS)
    print("Choose a search algorithm:\n")
    print("1. Breadth-first search (BFS)\n")
    print("2. Depth-first search (DFS)\n")
    choice = input("Enter your choice (1 or 2):\n")
    if choice == "1":
        algo = "BFS"
        path, explored = bfs(maze.grid, start, end)
    elif choice == "2":
        algo = "DFS"
        path, explored = dfs(maze.grid, start, end)
    else:
        print("Invalid choice!\n")
        return
    print("\nAlgorithm:", algo)

    # Checks if path found and shows results
    if path:
        maze.display_solution(path)
        print("\nResults:")
        print("\nMoves:", len(path) -1)
        print("\nCells explored:", explored)
    else:
        print("\nNo path to exit was found.")
        print("Cells explored:", explored)
if __name__ == "__main__":
    # Run program
    main()