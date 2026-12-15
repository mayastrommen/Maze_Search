# BFS and DFS Maze Search

This maze search application utilizes the Breadth-first and Depth-first Search algorithms 
to find a math through a given maze. It record how many cells were explored, and the total moves
in the final found path.

## Features

- Allows user to choose which search algorithm they would like to see implemented
- Records cells explored for each algorithm
- Records cells needed for given found path of each algorithm
- Shows the starting maze, and the final maze with path shown

## Usage
- (clone or download the repo)
- (have python3 installed)
- (open terminal in project directory)
- run: python3 main.py


Example Input:

'''
Maze Solver!

Starting Maze:

S 0 1 0 0
1 0 1 0 1
0 0 0 0 1
0 1 1 0 0
0 0 0 0 E
Choose a search algorithm:

1. Breadth-first search (BFS)

2. Depth-first search (DFS)

Enter your choice (1 or 2):
2

'''


Example Output:

'''
Algorithm: DFS

Solved Maze:
S + 1 0 0
1 + 1 0 1
0 + + + 1
0 1 1 + +
0 0 0 0 E

Results:

Moves: 8

Cells explored: 9
'''

## How it works

**Greedy Algorithm:** Algorithm that creates a solution by choosing best option step-by-step
without revisiting choices, or looking ahead.

**Implementation:** Uses Greedy Algorithm to choose the sequential cells in a maze to explore. Depending
on algorithm, uses different strategy for this task.

**BFS vs. DFS:** The BFS algorithm explored neighboring cells first, and uses a queue to achieve this.
The DFS algorithm chooses a direction and follows that direction as far as possible, uses a stack.

## Limitations

- Only one maze to be examined, does not offer variety in maze size or layout.

## Improvements

- Make different size/layout mazes
- Allow user to create a maze
- Ability to see/use more search algorithms

## Specifics

**Algorithm Steps:**
- BFS
1. Initializes queue and sets starting point, 'S'
2. Creates a visited list (to know what was already explored)
3. Remove first position from queue and checks if exit
4. Look at neighbors and check that they are in maze, not a wall, and not visited
5. Mark the valid neighbors as visited and add to queue
6. Repeat until exit found or queue empty
- DFS
1. Initializes stack and sets starting point, 'S'
2. Creates a visited list (to know what was already explored)
3. Remove most recently added position from stack
4. Checks if current position is exit
5. Look at neighbors and check that they are in maze, not a wall, and not visited
6. Mark the valid neighbors as visited and add to stack
7. Repeat until exit found or stack empty

**Time Complexity:** Both have O(R x C) time complexity, where R is number of rows and C is number of columns.
