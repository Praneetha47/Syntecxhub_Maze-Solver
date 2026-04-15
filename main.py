import time
from astar import a_star
from bfs import bfs
from visualize import visualize

def load_maze(filename):
    maze = []
    start = goal = None

    with open(filename, "r") as file:
        for i, line in enumerate(file):
            row = line.strip().split()
            maze.append(row)

            for j, val in enumerate(row):
                if val == "S":
                    start = (i, j)
                elif val == "G":
                    goal = (i, j)

    return maze, start, goal


def main():
    maze, start, goal = load_maze("maze.txt")

    print("Choose Algorithm:")
    print("1. A* Search")
    print("2. BFS")

    choice = input("Enter choice: ")

    if choice == "1":
        start_time = time.time()
        path, visited = a_star(maze, start, goal)
        end_time = time.time()

        print(f"A* Time: {end_time - start_time:.6f} sec")
        print(f"Visited Nodes: {len(visited)}")

        if path:
            visualize(maze, path, visited, "A* Search")
        else:
            print("No path found!")

    elif choice == "2":
        start_time = time.time()
        path, visited = bfs(maze, start, goal)
        end_time = time.time()

        print(f"BFS Time: {end_time - start_time:.6f} sec")
        print(f"Visited Nodes: {len(visited)}")

        if path:
            visualize(maze, path, visited, "BFS")
        else:
            print("No path found!")

    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()